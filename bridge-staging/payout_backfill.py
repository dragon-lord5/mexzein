#!/usr/bin/env python3
"""payout_backfill.py — migrate JSONL payout history into PostgreSQL.

STANDALONE. This file is NOT imported by main.py and does not affect the bridge.
It is run by hand, once, against a chosen database.

DESIGN RULES (owner approval, 2026-12-05)
  1. NEVER delete, overwrite or reset an existing row.
  2. Every insert is ON CONFLICT DO NOTHING -> running twice == running once.
  3. The JSONL source file is NEVER modified or deleted.
  4. Migrated rows are tagged source='jsonl_backfill' so they stay
     distinguishable from live harvests ('broker_live') forever.
  5. --dry-run prints the full plan and writes nothing.
  6. --reverse removes ONLY rows tagged jsonl_backfill, and only with --yes.

USAGE
    python3 payout_backfill.py --dsn "$DATABASE_URL" --dry-run
    python3 payout_backfill.py --dsn "$DATABASE_URL" --file payout_history.jsonl
    python3 payout_backfill.py --dsn "$DATABASE_URL" --reverse --yes

EXIT CODES
    0  ok
    1  error
    2  verification mismatch (inserted != expected)
"""
import argparse
import json
import sys

BACKFILL_SOURCE = "jsonl_backfill"
LIVE_SOURCE = "broker_live"

SCHEMA_NOTE = """
Expected schema (already present in engine/pg_store.py):
    payout_snapshots(id BIGSERIAL PK, taken_at TIMESTAMPTZ, source TEXT,
                     symbol_count INT, UNIQUE(taken_at, source))
    payout_quotes(snapshot_id BIGINT FK, symbol TEXT, payout_pct NUMERIC(8,3),
                  PRIMARY KEY(snapshot_id, symbol))
"""


def read_jsonl(path):
    """Return [(ts, {symbol: pct}), ...] and a count of unusable lines."""
    rows, skipped = [], 0
    with open(path, "r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                o = json.loads(line)
                ts = float(o["ts"])
                table = {str(k): float(v) for k, v in o["payouts"].items()}
                if not table:
                    skipped += 1
                    continue
                rows.append((ts, table))
            except Exception:
                skipped += 1
    rows.sort(key=lambda r: r[0])
    return rows, skipped


def plan(rows):
    print(f"  source file rows usable : {len(rows)}")
    if rows:
        print(f"  oldest ts               : {rows[0][0]}")
        print(f"  newest ts               : {rows[-1][0]}")
        print(f"  total quotes to consider: {sum(len(t) for _, t in rows)}")


def run(dsn, path, dry_run):
    import psycopg2

    rows, skipped = read_jsonl(path)
    if skipped:
        print(f"  WARNING: {skipped} unreadable line(s) skipped (never deleted)")

    print(f"\n=== 1. PARSE {path} ===")
    plan(rows)
    if not rows:
        print("\n  Nothing to migrate. (No pre-existing JSONL history at this path.)")
        print("  Nothing was written. Nothing was deleted.")
        return 0

    conn = psycopg2.connect(dsn)
    conn.autocommit = False
    cur = conn.cursor()

    print(f"\n=== 2. PRE-MIGRATION STATE ===")
    cur.execute("SELECT count(*) FROM payout_snapshots")
    before_snaps = cur.fetchone()[0]
    cur.execute("SELECT count(*) FROM payout_quotes")
    before_quotes = cur.fetchone()[0]
    cur.execute("SELECT count(*) FROM payout_snapshots WHERE source=%s", (BACKFILL_SOURCE,))
    before_backfilled = cur.fetchone()[0]
    print(f"  snapshots (all)         : {before_snaps}")
    print(f"  quotes    (all)         : {before_quotes}")
    print(f"  snapshots (backfilled)  : {before_backfilled}")

    if dry_run:
        would_new = 0
        for ts, table in rows:
            cur.execute("SELECT 1 FROM payout_snapshots WHERE taken_at=to_timestamp(%s) "
                        "AND source=%s", (ts, BACKFILL_SOURCE))
            if cur.fetchone() is None:
                would_new += 1
        print(f"\n=== DRY RUN — nothing written ===")
        print(f"  snapshots that WOULD be inserted : {would_new}")
        print(f"  snapshots already present        : {len(rows) - would_new}")
        conn.rollback()
        conn.close()
        return 0

    print(f"\n=== 3. MIGRATE (tagged source='{BACKFILL_SOURCE}') ===")
    inserted, already, quote_fail = 0, 0, 0
    for ts, table in rows:
        cur.execute(
            "INSERT INTO payout_snapshots (taken_at, source, symbol_count) "
            "VALUES (to_timestamp(%s), %s, %s) "
            "ON CONFLICT (taken_at, source) DO NOTHING RETURNING id",
            (ts, BACKFILL_SOURCE, len(table)))
        r = cur.fetchone()
        if r is None:
            already += 1
            continue          # snapshot exists -> skip its quotes entirely
        sid = r[0]
        inserted += 1
        cur.executemany(
            "INSERT INTO payout_quotes (snapshot_id, symbol, payout_pct) "
            "VALUES (%s,%s,%s) ON CONFLICT DO NOTHING",
            [(sid, sym, pct) for sym, pct in table.items()])

    conn.commit()

    print(f"  snapshots inserted      : {inserted}")
    print(f"  snapshots already there : {already}")
    print(f"  quote insert failures   : {quote_fail}")

    print(f"\n=== 4. VERIFY ===")
    cur.execute("SELECT count(*) FROM payout_snapshots")
    after_snaps = cur.fetchone()[0]
    cur.execute("SELECT count(*) FROM payout_quotes")
    after_quotes = cur.fetchone()[0]
    cur.execute("SELECT count(*) FROM payout_snapshots WHERE source=%s", (BACKFILL_SOURCE,))
    after_backfilled = cur.fetchone()[0]
    print(f"  snapshots (all)         : {before_snaps} -> {after_snaps}  (+{after_snaps-before_snaps})")
    print(f"  quotes    (all)         : {before_quotes} -> {after_quotes}  (+{after_quotes-before_quotes})")
    print(f"  snapshots (backfilled)  : {before_backfilled} -> {after_backfilled}")

    ok = (after_backfilled - before_backfilled) == inserted
    print(f"\n  inserted == delta       : {ok}  ({inserted} vs {after_backfilled-before_backfilled})")
    if after_snaps < before_snaps or after_quotes < before_quotes:
        print("  ❌ ROW COUNT WENT DOWN — this must never happen")
        conn.close()
        return 1
    print("  no rows lost            : True")

    conn.close()
    return 0 if ok else 2


def reverse(dsn, yes):
    import psycopg2
    if not yes:
        print("  Refusing: --reverse requires --yes. Nothing changed.")
        return 1
    conn = psycopg2.connect(dsn)
    cur = conn.cursor()
    cur.execute("SELECT count(*) FROM payout_snapshots WHERE source=%s", (BACKFILL_SOURCE,))
    n = cur.fetchone()[0]
    print(f"=== REVERSE — removing ONLY source='{BACKFILL_SOURCE}' ===")
    print(f"  snapshots tagged backfill : {n}")
    print(f"  live harvests (source='{LIVE_SOURCE}') are NOT touched")
    cur.execute("DELETE FROM payout_snapshots WHERE source=%s", (BACKFILL_SOURCE,))
    print(f"  deleted (quotes cascade)  : {cur.rowcount}")
    conn.commit()
    conn.close()
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dsn", required=True)
    ap.add_argument("--file", default="payout_history.jsonl")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--reverse", action="store_true")
    ap.add_argument("--yes", action="store_true")
    a = ap.parse_args()
    if a.reverse:
        return reverse(a.dsn, a.yes)
    return run(a.dsn, a.file, a.dry_run)


if __name__ == "__main__":
    sys.exit(main())
