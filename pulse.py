#!/usr/bin/env python3
"""
MEXZEIN HEARTBEAT - one beat, one permanent line.

WHAT THIS IS
    The heart the app was missing. Every hour it wakes, measures two things,
    and writes them down permanently:

        1. LIVE PAYOUTS   - what the broker is actually paying, per asset
        2. FORWARD SCORE  - how the pre-registered six cells are doing

WHAT THIS IS NOT
    It does not decide anything. It does not change a rule, a bar, a cell or a
    verdict. It has no broker keys and no order path. It watches and records.

WHY GIT IS THE LEDGER
    Render's free tier has no persistent disk - a file written there dies with
    the container. So the ledger lives in git: every beat is a commit, and a
    commit carries a timestamp that nobody - including its author - can quietly
    edit afterwards. That is not a nice property. It is the whole point.

HONESTY RULES BUILT IN
    * A failed beat is STILL WRITTEN, as FAIL with the reason. A gap you can see
      is a gap you can trust; a gap that silently vanishes is a lie.
    * Payouts are never interpolated or carried forward. A missing payout stays
      blank - never yesterday's number dressed up as today's.
"""
import csv
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone

APP_URL = os.getenv("APP_URL", "https://mexzein.onrender.com").rstrip("/")
LEDGER = os.getenv("LEDGER", "LEDGER.csv")
LATEST = os.getenv("LATEST", "LATEST.md")
TIMEOUT = int(os.getenv("TIMEOUT", "180"))

# the ten crypto OTC assets we track, and the column each writes to
SYM_MAP = {
    "BTCUSD_otc": "btc", "ETHUSD_otc": "eth", "SOL-USD_otc": "sol",
    "BNB-USD_otc": "bnb", "ADA-USD_otc": "ada", "DOGE_otc": "doge",
    "AVAX_otc": "avax", "LINK_otc": "link", "MATIC_otc": "matic",
    "LTCUSD_otc": "ltc",
}
LEDGER_COLS = (["utc", "status", "fwd_n", "fwd_win_pct", "fwd_verdict",
                "payouts_90plus", "payouts_total"]
               + list(SYM_MAP.values())
               + ["error"])


def get(path):
    """One GET against the app, retried once - free tier may be asleep."""
    last = None
    for _ in (1, 2):
        try:
            req = urllib.request.Request(APP_URL + path,
                                         headers={"User-Agent": "mexzein-heartbeat"})
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                return json.loads(r.read())
        except Exception as e:
            last = e
    raise RuntimeError("%s failed twice: %r" % (path, last))


def read_ledger():
    if not os.path.exists(LEDGER):
        return []
    with open(LEDGER, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_ledger(rows):
    d = os.path.dirname(LEDGER)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(LEDGER, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=LEDGER_COLS)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in LEDGER_COLS})


def bar_of(p):
    return 100.0 / (1.0 + p / 100.0)


def beat():
    now = datetime.now(timezone.utc)
    row = {k: "" for k in LEDGER_COLS}
    row["utc"] = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    row["status"] = "OK"
    errs = []

    fwd = None
    try:
        fwd = get("/api/forward")
        if "tally" not in fwd:
            errs.append("forward: %s" % str(fwd)[:120])
        else:
            t = fwd["tally"]
            row["fwd_n"] = t.get("n", "")
            row["fwd_win_pct"] = t.get("win_pct", "")
            row["fwd_verdict"] = fwd.get("verdict", "")
    except Exception as e:
        errs.append("forward: %s" % str(e)[:160])

    pays = {}
    try:
        p = get("/api/payouts")
        if not p.get("ok"):
            errs.append("payouts: %s" % str(p)[:120])
        else:
            all_p = p.get("payouts") or {}
            pays = {k: v for k, v in all_p.items()
                    if k.endswith("_otc") and not k.startswith("#")}
            row["payouts_total"] = len(pays)
            row["payouts_90plus"] = sum(1 for v in pays.values() if v >= 90)
            for otc, col in SYM_MAP.items():
                if otc in pays:
                    row[col] = pays[otc]
    except Exception as e:
        errs.append("payouts: %s" % str(e)[:160])

    if errs:
        row["status"] = "FAIL"
        row["error"] = " | ".join(errs)

    rows = read_ledger()
    rows.append(row)
    write_ledger(rows)
    write_latest(rows, fwd, pays, now)

    print("%s  %s  fwd n=%s %s  payouts 90+=%s/%s  %s" % (
        row["utc"], row["status"],
        row["fwd_n"] or "-",
        (str(row["fwd_win_pct"]) + "%") if row["fwd_win_pct"] != "" else "-",
        row["payouts_90plus"] or "-", row["payouts_total"] or "-",
        row["error"] or ""))
    return row


def write_latest(rows, fwd, pays, now):
    ok = [r for r in rows if r.get("status") == "OK"]
    first = rows[0]["utc"] if rows else now.strftime("%Y-%m-%dT%H:%M:%SZ")

    L = []
    L.append("# \U0001FAC0 MEXZEIN \u2014 HEARTBEAT")
    L.append("")
    L.append("**Last beat:** `%s`  " % now.strftime("%Y-%m-%dT%H:%M:%SZ"))
    L.append("**First beat:** `%s`  " % first)
    L.append("**Beats recorded:** %d \u00b7 **failures:** %d" % (len(rows), len(rows) - len(ok)))
    L.append("")
    L.append("*Rewritten every hour by the heart. The full history lives in")
    L.append("`heartbeat/LEDGER.csv` and in the git history behind it.*")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## \U0001F52C THE FORWARD TEST")
    L.append("")
    if fwd and "tally" in fwd:
        t = fwd["tally"]
        n = t.get("n", 0) or 0
        bar = fwd.get("bar", {})
        L.append("| | |")
        L.append("|---|---|")
        L.append("| **Verdict** | **%s** |" % fwd.get("verdict", "?"))
        L.append("| Pooled win | **%s%%** |" % t.get("win_pct", "\u2014"))
        L.append("| Bar at %s%% payout | %s%% |" % (bar.get("payout_pct", 92),
                                                   bar.get("win_pct", "\u2014")))
        L.append("| Graded bets | **%d** of 500 |" % n)
        L.append("| Wins / Losses | %s / %s |" % (t.get("wins", "\u2014"), t.get("losses", "\u2014")))
        L.append("| Flats (shown, never hidden) | %s |" % t.get("flats", "\u2014"))
        L.append("| Wilson 95%% CI | %s%% \u2013 %s%% |" % (t.get("ci_lo", "\u2014"), t.get("ci_hi", "\u2014")))
        L.append("| Bootstrap p | %s |" % (t.get("boot_p", "\u2014")))
        L.append("| Frozen at | %s |" % fwd.get("frozen_at", "\u2014"))
        L.append("")
        filled = int(min(100, n / 5.0) / 5)
        L.append("`%s%s` %d/500" % ("\u2588" * filled, "\u2591" * (20 - filled), n))
        L.append("")
        cells = fwd.get("by_cell") or {}
        if cells and bar.get("win_pct"):
            L.append("| cell | n | win% | vs bar |")
            L.append("|---|---|---|---|")
            for k, v in sorted(cells.items(), key=lambda kv: -kv[1]["win_pct"]):
                L.append("| %s | %d | %.2f%% | %+.2f |"
                         % (k, v["n"], v["win_pct"], v["win_pct"] - bar["win_pct"]))
            L.append("")
    else:
        L.append("_Forward test was unreachable on the last beat._")
        L.append("")
    L.append("---")
    L.append("")
    L.append("## \U0001F4B0 LIVE PAYOUTS")
    L.append("")
    if pays:
        hi = sum(1 for v in pays.values() if v >= 90)
        L.append("**%d of %d crypto OTC assets pay 90%%+ right now.**" % (hi, len(pays)))
        L.append("")
        L.append("| asset | payout | needs to win | tradable |")
        L.append("|---|---|---|---|")
        for k, v in sorted(pays.items(), key=lambda kv: -kv[1]):
            if k not in SYM_MAP:
                continue
            flag = "\u2705 yes" if v >= 90 else ("\u26a0\ufe0f marginal" if v >= 80 else "\u274c no")
            L.append("| %s | **%d%%** | %.2f%% | %s |" % (SYM_MAP[k].upper(), v, bar_of(v), flag))
        L.append("")
        L.append("*A payout of 92% needs 52.08% accuracy just to break even.*")
    else:
        L.append("_Payouts were unreachable on the last beat._")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## \U0001F4C8 LAST 24 BEATS")
    L.append("")
    if rows:
        L.append("| utc | status | fwd n | win% | 90%+ |")
        L.append("|---|---|---|---|---|")
        for r in reversed(rows[-24:]):
            L.append("| %s | %s | %s | %s | %s |"
                     % (r["utc"], r["status"], r.get("fwd_n") or "\u2014",
                        r.get("fwd_win_pct") or "\u2014",
                        r.get("payouts_90plus") or "\u2014"))
        L.append("")
    L.append("---")
    L.append("")
    L.append("**The heart decides nothing.** No order path, no broker keys, no")
    L.append("ability to change a rule. It watches, and it writes it down.")
    L.append("")

    d = os.path.dirname(LATEST)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(LATEST, "w", encoding="utf-8") as f:
        f.write("\n".join(L))


if __name__ == "__main__":
    try:
        beat()
    except Exception as e:
        print("HEARTBEAT FAILED: %r" % e, file=sys.stderr)
        sys.exit(1)
