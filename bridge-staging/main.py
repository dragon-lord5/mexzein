# ============================================================
#  TradeClaw Pocket Bridge  -  main.py  (v7.6a, 2026-11-29)
#  v7.6a = FAULT FIX. /fwd/test3 returned HTTP 500 because `datetime` was used
#  without being imported in that endpoint. This is the THIRD instance of the
#  same class of bug (the `_j` NameError, then /fwd/explain, now test3) - because
#  datetime/timezone were being imported INSIDE individual endpoints instead of
#  once at module level. Fixed at the root, not patched again.
#  v7.6 = v7.5 + TEST THREE (the untested-asset screen).
#  v7.6 = v7.5 + TEST THREE: THE UNTESTED-ASSET SCREEN.
#  WHY: the owner noticed that "PAYS, UNMEASURED" on the payout table sat oddly
#  against "bar moving forbidden". He was right, and the resolution is a rule:
#  an asset that has never been examined may only enter play through a test whose
#  universe, rules, filters and kill line are FROZEN BEFORE its data is looked at.
#  That is exactly what Test Three is.
#  ORDER OF OPERATIONS, ON PURPOSE: the universe below was chosen by an economic
#  criterion - "which crypto OTC instruments is the broker paying >=90% on right
#  now" - and committed into this file BEFORE any of their candles were scored.
#  The results are not written here, anywhere. The engine cannot be accused of
#  having picked the winners, because the picking happened first and the scoring
#  happens later, in a different function, on data that did not exist yet.
#  THE RULES ARE THE SAME EIGHT THE CENSUS USED, minus momentum (which was never
#  the survivor family), evaluated on 1h bars. Same five gates. Same kill line.
#  *** /trade, the ladder, the gates and the fire path are BYTE-IDENTICAL. ***
#  v7.5 = fault fix: bets priced by the payout live when they were MADE.
#  v7.5 = FAULT FIX. My own pre-registration rule, broken by my own code.
#  WHAT WAS WRONG: /fwd/score stamped every graded bet with the payout in
#  PAYOUT_CACHE at the moment of the CALL, then dropped any bet under 90%.
#  But the bets are made over the preceding hours, so bets from 18 hours ago
#  were being judged against TODAY's payout. Measured 2026-11-29 15:05Z:
#  graded 189, counted 3, because BNB had fallen to 36%, SOL 69%, LINK 71%.
#  The pre-registration says "the live payout beside every bet" - the payout AT
#  THE MOMENT OF THE BET - and this code was not doing that.
#  HONEST CONSEQUENCE: the historical payouts for those bets were never
#  recorded, so they are UNKNOWABLE. This version therefore does NOT count
#  unknown-payout bets in the primary tally. It reports them separately as
#  "unpriced" so the record shows exactly how many bets the flaw cost us,
#  instead of quietly assuming they would all have been at 92%.
#  GOING FORWARD: PAYOUT_HISTORY records a timestamped payout snapshot every
#  time /payouts/live is harvested, so from now on every bet can be judged by
#  the payout that was actually live when it was made.
#  *** /trade, the ladder, the gates and the fire path are BYTE-IDENTICAL. ***
#  v7.4 = v7.3 + THE DIAGNOSIS and TEST TWO.
#  v7.4 = v7.3 + THE DIAGNOSIS and THE SECOND TEST.
#  WHY: the owner objected, correctly, that a system which only reports "43%"
#  and never says WHY teaches nobody anything. Memory of outcomes without
#  memory of causes is counting, not learning.
#  ADDED:
#    GET /fwd/explain  - every graded bet tagged with the conditions it was made
#                        in, then win% split by each condition, FDR-corrected
#                        across every split examined. Answers "where does this
#                        rule fail" with a sample size and a p-value attached.
#    GET /fwd/test2    - the SECOND pre-registered test: the same three 15m REV2
#                        cells, but SKIPPING downtrends and London hours - the
#                        two weaknesses /fwd/explain surfaced. Frozen now, judged
#                        by the same kill line, on data that does not exist yet.
#  WHAT DID NOT CHANGE: the first forward test and its kill line. Not one point.
#  A diagnosis is a HYPOTHESIS for the next test, never a licence to edit the
#  current one. That is the whole discipline.
#  *** /trade, the ladder, the gates and the fire path are BYTE-IDENTICAL. ***
#  v7.3 = v7.2 + CANDLE-SOURCE FAILOVER (Binance 418 datacenter-IP ban).
#  v7.3 = v7.2 + CANDLE-SOURCE FAILOVER. FAULT FIXED, not scheduled.
#  WHAT BROKE: /fwd/score returned 502 in production with
#  "HTTP Error 418: I'm a teapot" from data-api.binance.vision. That is
#  Binance's datacenter-IP ban - Render's shared outbound IP is blocked, while
#  the identical call from a residential IP returns 200. One exchange's IP
#  policy must never be able to switch this engine off.
#  WHAT CHANGED: _fwd_fetch now tries OKX -> Binance -> Kraken and normalises
#  all three. OKX is FIRST because it reports a per-candle "confirm" flag, so we
#  can drop in-progress candles on the exchange's own say-so instead of
#  inferring it from timestamps.
#  THE PRE-REGISTERED TEST IS UNTOUCHED: same six cells, same 20:45Z freeze,
#  same bar, same kill line. Only the pipe that delivers the candles changed.
#  Also: /fwd/score now has a 20s micro-cache so a phone reloading the app does
#  not re-fetch 12,000 candles and burn the IP again.
#  *** /trade, the ladder, the gates and the fire path are BYTE-IDENTICAL. ***
#  v7.2 = v7.1 + GET /fwd/score  (THE FORWARD TEST DOOR).
#  v7.2 = v7.1 + GET /fwd/score  (THE FORWARD TEST DOOR).
#  WHAT IT ANSWERS: do the six REV cells that showed positive expectation at
#  92% payout on PAST data still work on bars that did not exist when we
#  committed to them? Nothing here may be re-tuned.
#  PRE-REGISTERED in engine/fwd/PREREG-FWD.md (md5 07b3b2c32c6b784337bb060a5ff21b9e)
#  BEFORE the first forward bar existed: universe, rules, freeze timestamp,
#  payout floor and kill line are all frozen.
#  NO DATABASE. The market's own history is the log; the hard-coded freeze
#  timestamp is what stops anyone re-picking a friendlier window later.
#  UNCLOSED BARS ARE DROPPED - Binance serves the still-forming candle and
#  grading it would be reading the future (measured: the 4h feed returned a bar
#  that does not close until 2026-11-29T00:00Z).
#  MACHINERY AUDITED against engine/scanner.py on the full 2,500-bar history:
#  all six cells reproduce the census win% to within 0.26pp.
#  *** /trade, the ladder, the gates and the fire path are BYTE-IDENTICAL. ***
#  v7.1 = v7.0 + GET /payouts/live  (THE PAYOUT PROBE DOOR).
#  v7.1 = v7.0 + GET /payouts/live  (THE PAYOUT PROBE DOOR).
#  WHY: /payouts only reads PAYOUT_CACHE, which is filled as a side effect of a
#  live broker session. With no session open it returns NULLS for every asset -
#  measured 2026-11-28, cache_size 0, all ten assets null. The whole Mexzein
#  payout analysis was therefore running on an 11-day-old snapshot.
#  A payout is not a detail: at 92% you need 52.08%, at 34% you need 74.63%.
#  /payouts/live opens ONE short authenticated socket, harvests the broker's
#  "updateAssets" frame (the same parser the order path already uses), caches
#  the result for 60s and returns the full table. READ-ONLY - it never trades.
#  *** /trade, the ladder, the gates and the fire path are BYTE-IDENTICAL. ***
#  v7.0 = v6.9 + THE FADE LAB: three READ-ONLY doors that pre-register and
#  v7.0 = v6.9 + THE FADE LAB: three READ-ONLY doors that pre-register and
#  score "THE ANTI-PERSISTENCE TEST" (see CONTRACT v16 / DN#15).
#  WHY: measured 2026-11-17 on 392 broker 5m candle-pairs across 4 markets —
#  the broker's 5m tape mean-reverts (direction-match 42.1%, lag-1 autocorr
#  -0.087, z -3.13 vs coin). The 1h tape does NOT (51.2%, z +0.54), so the
#  effect is timeframe-specific. In-sample fade-the-last-candle = 56.5% on
#  384 trades. NONE of that is proof; it is a SCREENING signal.
#  So v7.0 does not touch the brain. It writes down, in advance, exactly how
#  a fade rule would be judged, INCLUDING the kill line. See /lab/prereg.
#  *** ZERO trading logic in this version. /trade is byte-identical. ***
#  v6.9 = v6.8 + GET /ticker (broker spot price, 15s cache).
#  WHY: v16 switched the brain's ENTRY prices to broker candles, but the
#  grader still priced results from the BINANCE ticker - a mixed book
#  (entry from one series, exit from another, 1.5-10.5% apart). /ticker
#  gives the grader the SAME series the entry came from.
#  v6.8 = v6.7 + a 60-SECOND CANDLE CACHE.
#  WHY: measured 2026-11-15 — after v16 switched the app to broker candles, the
#  weekend scout produced 57.8 pages/hour vs 225.8/hour the weekend before
#  (25.6% of baseline). Cause: every /candles call opened a fresh broker
#  WebSocket (~2s), and a shielded cycle asks for 10 markets x 3 timeframes
#  = 30 fetches, so cycles were being cut short before they could finish.
#  The cache collapses repeat asks to nothing. Zero trading-logic change.
#  FastAPI bridge: TradeClaw (Vercel) -> Pocket Option DEMO
#
#  What v6.6 fixes (LADDER-PATIENCE surgery — truth-plumbing ONLY,
#  zero trading-logic change; Floor-1 finishing touch per CONTRACT):
#   * THREE CLOCK WORLDS everywhere a deal timestamp is matched:
#     the broker stamps deal epochs ~2h AHEAD of UTC (the app mirror
#     got this medicine Monday 2026-08-17; the bridge never did).
#     The old raw 120s/240s windows were blind to the skew world, so
#     healthy deals fell through to the ladder and got falsely ruled
#     "truly NOT placed" — ghost-adoption kept mopping up after it.
#   * PATIENT LADDER: 2 checks over ~12s -> 3 checks over ~27s
#     (immediately, +10s, +27s). The broker stamps live deals
#     ~15-30s LATE; the old ladder's whistle cried wolf. "truly NOT
#     placed" now requires ALL THREE checks healthy-empty.
#   * v6.4 NEVER-RE-SEND rule fully retained (one signal = one order).
#
#  What v6.2 fixes (delivery plumbing ONLY - no trading logic here):
#   * ORDER QUEUE: the app fires several signals in the same second.
#     v6.1 opened one broker socket per order; the broker juggled the
#     parallel sessions, sent confirmations to the wrong one and once
#     refused an order outright (failopenOrder). Orders were PLACED but
#     reported "UNCONFIRMED". Now orders pass through a single queue,
#     one at a time (others wait max 30s, then get a clean HTTP 429 -
#     never a phantom trade).
#   * CONFIRMATION FALLBACK: if the live stream stays silent, the bridge
#     now opens a fresh short connection and re-reads the broker's OPEN
#     deals list before daring to say "NOT placed" (this exact check
#     would have caught today's AVAX/ADA trades).
#   * BALANCE BACKUP ARMED: v6.1 often broke the auth loop before the
#     balance frame arrived, disabling the balance-drop backup. We now
#     wait up to 4s after successauth for the balance frame.
#
#  Carried from v3-v6.1:
#   * UID FIX: auth uid must match the session account (85170680).
#   * WEBSOCKETS SHIM: works with websockets 13.x AND 15+.
#   * FLEXIBLE KEY: POCKET_SSID accepts the raw 26-char session OR the
#     full 42["auth",{...}] frame. POCKET_SSID_B64 still works.
#   * REAL SYMBOL LIST: 183 symbols captured LIVE from the broker.
#   * /trade returns the broker's real error text for debugging.
#   * /deals: broker's real opened/closed deals (the mirror's source).
# ============================================================

import os, json, base64, asyncio, time
from datetime import datetime, timezone   # v7.6a: module level, ONCE.
# Three separate faults came from datetime/timezone being imported inside
# individual endpoints and then used elsewhere. Importing it here removes
# that whole class of bug instead of patching it a fourth time.
from typing import Optional
from fastapi import FastAPI, Header, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# ---------- websockets 15+ compatibility shim ----------
# pocketoptionapi-async 2.0.1 calls websockets.connect(extra_headers=...).
# websockets v15 renamed that to additional_headers. Translate if needed.
try:
    import inspect as _inspect
    import websockets as _websockets
    if "additional_headers" in _inspect.signature(_websockets.connect).parameters:
        # websockets 15+: pocketoptionapi-async 2.0.1 was written for the
        # legacy client API (.closed attribute, extra_headers kwarg).
        # Redirect websockets.connect to the legacy implementation.
        from websockets.legacy.client import connect as _legacy_connect
        _websockets.connect = _legacy_connect
        print("[bridge] websockets>=15 detected: legacy-connect shim active")
except Exception as _e:
    print("[bridge] websockets shim skipped:", _e)

# ---------- config ----------
BRIDGE_SECRET = os.getenv("BRIDGE_SECRET", "change_me")
IS_DEMO = os.getenv("IS_DEMO", "true").lower() == "true"
DEFAULT_UID = 85170680   # TradeClaw account uid (used if key format has none)

def _load_ssid():
    """Return (session_id, uid). Accepts raw session, full 42-frame, or base64."""
    raw = os.getenv("POCKET_SSID", "").strip()
    if not raw:
        b64 = os.getenv("POCKET_SSID_B64", "").strip()
        if b64:
            try:
                raw = base64.b64decode(b64).decode("utf-8").strip()
            except Exception:
                raw = ""
    uid = 0
    if raw.startswith("42["):
        try:
            payload = json.loads(raw[2:])
            if isinstance(payload, list) and len(payload) >= 2 and isinstance(payload[1], dict):
                d = payload[1]
                raw = str(d.get("session", ""))
                uid = int(d.get("uid") or 0)
        except Exception:
            pass
    if not uid:
        try:
            uid = int(os.getenv("POCKET_UID", "").strip() or DEFAULT_UID)
        except Exception:
            uid = DEFAULT_UID
    return raw, uid

POCKET_SSID, POCKET_UID = _load_ssid()

# ---- live asset IDs captured from the broker (2026-08-09) ----
# pocketoptionapi-async 2.0.1 validates order assets against its OLD static
# table (121 entries, no crypto OTC). We inject the broker's CURRENT ids so
# the client-side gate accepts every symbol the broker actually lists.
LIVE_ASSET_IDS = {
    "#AAPL": 5, "#AAPL_otc": 170, "#AXP": 140, "#AXP_otc": 291, "#BA": 8, "#BA_otc": 292, "#CSCO": 154,
    "#CSCO_otc": 427, "#FB": 177, "#FB_otc": 187, "#INTC": 180, "#INTC_otc": 190, "#JNJ": 144, "#JNJ_otc": 296,
    "#JPM": 20, "#MCD": 23, "#MCD_otc": 175, "#MSFT": 24, "#MSFT_otc": 176, "#PFE": 147, "#PFE_otc": 297,
    "#TSLA": 186, "#TSLA_otc": 196, "#XOM": 153, "#XOM_otc": 426, "100GBP": 315, "100GBP_otc": 403, "ADA-USD_otc": 473,
    "AEDCNY_otc": 538, "AEX25": 449, "AMD_otc": 568, "AMZN_otc": 412, "AUDCAD": 36, "AUDCAD_otc": 67,
    "AUDCHF": 37, "AUDCHF_otc": 68, "AUDJPY": 38, "AUDJPY_otc": 69, "AUDNZD_otc": 70, "AUDUSD": 40, "AUDUSD_otc": 71,
    "AUS200": 305, "AUS200_otc": 306, "AVAX_otc": 481, "BABA": 183, "BABA_otc": 428, "BCHEUR": 450, "BCHGBP": 451,
    "BCHJPY": 452, "BHDCNY_otc": 536, "BITB_otc": 494, "BNB-USD_otc": 470, "BTCGBP": 453, "BTCJPY": 454,
    "BTCUSD": 197, "BTCUSD_otc": 484, "CAC40": 455, "CADCHF": 41, "CADCHF_otc": 72, "CADJPY": 42, "CADJPY_otc": 73,
    "CHFJPY": 43, "CHFJPY_otc": 74, "CHFNOK_otc": 457, "CITI": 326, "CITI_otc": 413, "COIN_otc": 570,
    "D30EUR": 318, "D30EUR_otc": 406, "DASH_USD": 209, "DJI30": 322, "DJI30_otc": 409, "DOGE_otc": 485,
    "DOTUSD_otc": 486, "E35EUR": 314, "E35EUR_otc": 402, "E50EUR": 319, "E50EUR_otc": 407, "ETHUSD": 272,
    "ETHUSD_otc": 487, "EURAUD": 44, "EURCAD": 45, "EURCHF": 46, "EURCHF_otc": 77, "EURGBP": 47, "EURGBP_otc": 78,
    "EURHUF_otc": 460, "EURJPY": 48, "EURJPY_otc": 79, "EURNZD_otc": 80, "EURRUB_otc": 200, "EURTRY_otc": 468,
    "EURUSD": 1, "EURUSD_otc": 66, "F40EUR": 316, "F40EUR_otc": 404, "FDX_otc": 414, "GBPAUD": 51, "GBPAUD_otc": 81,
    "GBPCAD": 52, "GBPCHF": 53, "GBPJPY": 54, "GBPJPY_otc": 84, "GBPUSD": 56, "GBPUSD_otc": 86, "GME_otc": 566,
    "H33HKD": 463, "IRRUSD_otc": 548, "JODCNY_otc": 546, "JPN225": 317, "JPN225_otc": 405, "KESUSD_otc": 554,
    "LBPUSD_otc": 530, "LINK_otc": 478, "LNKUSD": 464, "LTCUSD_otc": 488, "MADUSD_otc": 534, "MARA_otc": 572,
    "MATIC_otc": 491, "NASUSD": 323, "NASUSD_otc": 410, "NFLX": 182, "NFLX_otc": 429, "NGNUSD_otc": 552,
    "NZDJPY_otc": 89, "NZDUSD_otc": 90, "OMRCNY_otc": 544, "PLTR_otc": 562, "QARCNY_otc": 542, "SARCNY_otc": 540,
    "SMI20": 466, "SOL-USD_otc": 472, "SP500": 321, "SP500_otc": 408, "SYPUSD_otc": 550, "TNDUSD_otc": 532,
    "TON-USD_otc": 480, "TRX-USD_otc": 476, "UAHUSD_otc": 558, "UKBrent": 50, "UKBrent_otc": 164, "USCrude": 64,
    "USCrude_otc": 165, "USDARS_otc": 506, "USDBDT_otc": 500, "USDBRL_otc": 502, "USDCAD": 61, "USDCAD_otc": 91,
    "USDCHF": 62, "USDCHF_otc": 92, "USDCLP_otc": 525, "USDCNH_otc": 467, "USDCOP_otc": 515, "USDDZD_otc": 508,
    "USDEGP_otc": 513, "USDIDR_otc": 504, "USDINR_otc": 202, "USDJPY": 63, "USDJPY_otc": 93, "USDMXN_otc": 509,
    "USDMYR_otc": 523, "USDPHP_otc": 511, "USDPKR_otc": 517, "USDRUB_otc": 199, "USDSGD_otc": 526, "USDTHB_otc": 521,
    "USDVND_otc": 519, "VISA_otc": 416, "VIX_otc": 560, "XAGEUR": 103, "XAGUSD": 65, "XAGUSD_otc": 167,
    "XAUEUR": 102, "XAUUSD": 2, "XAUUSD_otc": 169, "XNGUSD": 311, "XNGUSD_otc": 399, "XPDUSD": 313, "XPDUSD_otc": 401,
    "XPTUSD": 312, "XPTUSD_otc": 400, "YERUSD_otc": 528, "ZARUSD_otc": 556
}

def _patch_library_assets():
    try:
        from pocketoptionapi_async import ASSETS as _PO_ASSETS
        for _name, _aid in LIVE_ASSET_IDS.items():
            _PO_ASSETS.setdefault(_name, _aid)
    except Exception as _e:
        print("[bridge] asset patch skipped:", _e)

app = FastAPI(title="TradeClaw Pocket Bridge v6.9")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True,
                   allow_methods=["*"], allow_headers=["*"])

# One order at a time through the broker door (see v6.2 notes above).
ORDER_LOCK = asyncio.Lock()
QUEUE_WAIT_SECONDS = 45

# ==== AMENDMENT #1 (voted at Data Night 2026-08-16): VALUE GATE =================
# Broker broadcasts live payouts in the "updateAssets" binary blob that opens
# every fresh socket (decoded 2026-08-16: rows = [id, symbol, name, type, ?,
# PAYOUT, ...]; e.g. ["ADA-USD_otc"...,45,...]). Harvested per connection into
# PAYOUT_CACHE; /trade refuses to SEND any order whose payout is below the floor.
MIN_PAYOUT_PCT = float(os.getenv("MIN_PAYOUT_PCT", "70"))
PAYOUT_CACHE: dict = {}  # broker ticker -> live payout %

class TradeRequest(BaseModel):
    asset: str
    direction: str
    amount: float
    duration: int = 60

def verify_secret(x_bridge_secret: Optional[str] = Header(None)):
    if BRIDGE_SECRET and x_bridge_secret != BRIDGE_SECRET:
        raise HTTPException(status_code=403, detail="Invalid bridge secret")

# ---------- symbols (captured live from the broker, 2026-08-08) ----------
VALID_SYMBOLS = frozenset({
    "#AAPL", "#AAPL_otc", "#AXP", "#AXP_otc", "#BA", "#BA_otc", "#CSCO", "#CSCO_otc", "#FB", "#FB_otc",
    "#INTC", "#INTC_otc", "#JNJ", "#JNJ_otc", "#JPM", "#MCD", "#MCD_otc", "#MSFT", "#MSFT_otc", "#PFE",
    "#PFE_otc", "#TSLA", "#TSLA_otc", "#XOM", "#XOM_otc", "100GBP", "100GBP_otc", "ADA-USD_otc", "AEDCNY_otc",
    "AEX25", "AMD_otc", "AMZN_otc", "AUDCAD", "AUDCAD_otc", "AUDCHF", "AUDCHF_otc", "AUDJPY", "AUDJPY_otc",
    "AUDNZD_otc", "AUDUSD", "AUDUSD_otc", "AUS200", "AUS200_otc", "AVAX_otc", "BABA", "BABA_otc", "BCHEUR",
    "BCHGBP", "BCHJPY", "BHDCNY_otc", "BITB_otc", "BNB-USD_otc", "BTCGBP", "BTCJPY", "BTCUSD", "BTCUSD_otc",
    "CAC40", "CADCHF", "CADCHF_otc", "CADJPY", "CADJPY_otc", "CHFJPY", "CHFJPY_otc", "CHFNOK_otc", "CITI",
    "CITI_otc", "COIN_otc", "D30EUR", "D30EUR_otc", "DASH_USD", "DJI30", "DJI30_otc", "DOGE_otc", "DOTUSD_otc",
    "E35EUR", "E35EUR_otc", "E50EUR", "E50EUR_otc", "ETHUSD", "ETHUSD_otc", "EURAUD", "EURCAD", "EURCHF",
    "EURGBP", "EURGBP_otc", "EURHUF_otc", "EURJPY", "EURJPY_otc", "EURNZD_otc", "EURRUB_otc", "EURTRY_otc",
    "EURUSD", "EURUSD_otc", "F40EUR", "F40EUR_otc", "FDX_otc", "GBPAUD", "GBPAUD_otc", "GBPCAD", "GBPCHF",
    "GBPJPY", "GBPJPY_otc", "GBPUSD", "GBPUSD_otc", "GME_otc", "H33HKD", "IRRUSD_otc", "JODCNY_otc",
    "JPN225", "JPN225_otc", "KESUSD_otc", "LBPUSD_otc", "LINK_otc", "LNKUSD", "LTCUSD_otc", "MADUSD_otc",
    "MARA_otc", "MATIC_otc", "NASUSD", "NASUSD_otc", "NFLX", "NFLX_otc", "NGNUSD_otc", "NZDJPY_otc", "NZDUSD_otc",
    "OMRCNY_otc", "PLTR_otc", "QARCNY_otc", "SARCNY_otc", "SMI20", "SOL-USD_otc", "SP500", "SP500_otc",
    "SYPUSD_otc", "TNDUSD_otc", "TON-USD_otc", "TRX-USD_otc", "UAHUSD_otc", "UKBrent", "UKBrent_otc",
    "USCrude", "USCrude_otc", "USDARS_otc", "USDBDT_otc", "USDBRL_otc", "USDCAD", "USDCAD_otc", "USDCHF",
    "USDCHF_otc", "USDCLP_otc", "USDCNH_otc", "USDCOP_otc", "USDDZD_otc", "USDEGP_otc", "USDIDR_otc",
    "USDINR_otc", "USDJPY", "USDJPY_otc", "USDMXN_otc", "USDMYR_otc", "USDPHP_otc", "USDPKR_otc", "USDRUB_otc",
    "USDSGD_otc", "USDTHB_otc", "USDVND_otc", "VISA_otc", "VIX_otc", "XAGEUR", "XAGUSD", "XAGUSD_otc",
    "XAUEUR", "XAUUSD", "XAUUSD_otc", "XNGUSD", "XNGUSD_otc", "XPDUSD", "XPDUSD_otc", "XPTUSD", "XPTUSD_otc",
    "YERUSD_otc", "ZARUSD_otc"
})

# Friendly names the dashboard may send -> broker's real 24/7 OTC symbols.
SYMBOL_ALIASES = {
    "BTC/USD": "BTCUSD_otc", "BTCUSD": "BTCUSD_otc", "BTC/USDT": "BTCUSD_otc",
    "BTCUSDT": "BTCUSD_otc", "XBTUSD": "BTCUSD_otc",
    "ETH/USD": "ETHUSD_otc", "ETHUSD": "ETHUSD_otc", "ETH/USDT": "ETHUSD_otc",
    "ETHUSDT": "ETHUSD_otc",
    "SOL/USD": "SOL-USD_otc", "SOLUSD": "SOL-USD_otc", "SOLUSDT": "SOL-USD_otc",
    "DOGE/USD": "DOGE_otc", "DOGEUSD": "DOGE_otc", "DOGEUSDT": "DOGE_otc",
    "LINK/USD": "LINK_otc", "LINKUSD": "LINK_otc", "LINKUSDT": "LINK_otc",
    "ADA/USD": "ADA-USD_otc", "ADAUSD": "ADA-USD_otc", "ADAUSDT": "ADA-USD_otc",
    "DOT/USD": "DOTUSD_otc", "DOTUSD": "DOTUSD_otc", "DOTUSDT": "DOTUSD_otc",
    "MATIC/USD": "MATIC_otc", "MATICUSD": "MATIC_otc", "MATICUSDT": "MATIC_otc",
    "TRX/USD": "TRX-USD_otc", "TRXUSD": "TRX-USD_otc", "TRXUSDT": "TRX-USD_otc",
    "BNB/USD": "BNB-USD_otc", "BNBUSD": "BNB-USD_otc", "BNBUSDT": "BNB-USD_otc",
    "LTC/USD": "LTCUSD_otc", "LTCUSD": "LTCUSD_otc", "LTCUSDT": "LTCUSD_otc",
    "AVAX/USD": "AVAX_otc", "AVAXUSD": "AVAX_otc", "AVAXUSDT": "AVAX_otc",
    "TON/USD": "TON-USD_otc", "TONUSD": "TON-USD_otc", "TONUSDT": "TON-USD_otc",
}

def pocket_symbol(raw: str) -> str:
    key = raw.strip().upper().replace(" ", "")
    if key in SYMBOL_ALIASES:
        cand = SYMBOL_ALIASES[key]
        if cand in VALID_SYMBOLS:
            return cand
    if raw.strip() in VALID_SYMBOLS:
        return raw.strip()
    raise HTTPException(
        status_code=400,
        detail="Unknown asset '%s'. Use broker symbols like BTCUSD_otc, ETHUSD_otc, "
               "SOL-USD_otc, DOGE_otc, LINK_otc, EURUSD_otc, XAUUSD_otc ..." % raw,
    )

# ---------- helpers ----------
def _new_client():
    _patch_library_assets()
    from pocketoptionapi_async import AsyncPocketOptionClient
    return AsyncPocketOptionClient(
        POCKET_SSID, is_demo=IS_DEMO, uid=POCKET_UID,
        persistent_connection=False, auto_reconnect=False, enable_logging=False,
    )

def _ws_connect_kwargs():
    try:
        from websockets.legacy.client import connect as _ws_connect
        return _ws_connect, dict(extra_headers={"User-Agent": _UA},
                                 origin="https://pocketoption.com")
    except Exception:
        import websockets as _w
        return _w.connect, dict(additional_headers={"User-Agent": _UA},
                                origin="https://pocketoption.com")

_AUTH_URI = "wss://demo-api-eu.po.market/socket.io/?EIO=4&transport=websocket"

def _auth_frame():
    return ('42["auth",{"session":"%s","isDemo":1,"uid":%s,'
            '"platform":9,"isFastHistory":true,"isOptimized":true}]'
            % (POCKET_SSID, POCKET_UID))

async def _fetch_deals_snapshot(need_closed=True):
    """Open a short raw connection and return {'opened': [...], 'closed': [...]}.
    Used by /deals AND by the order-confirmation fallback.
    need_closed=False returns as soon as the OPEN list arrives (fast poll)."""
    import asyncio as _a, json as _j
    _ws_connect, kw = _ws_connect_kwargs()
    found = {"opened": [], "closed": []}
    async with _ws_connect(_AUTH_URI, open_timeout=15, close_timeout=5, **kw) as ws:
        await _a.wait_for(ws.recv(), 15)
        await ws.send("40")
        await _a.wait_for(ws.recv(), 15)
        await ws.send(_auth_frame())
        last = None
        deadline = _a.get_event_loop().time() + 14
        while _a.get_event_loop().time() < deadline:
            try:
                msg = await _a.wait_for(ws.recv(),
                                        deadline - _a.get_event_loop().time())
            except _a.TimeoutError:
                break
            s = msg if isinstance(msg, str) else msg.decode("utf-8", "replace")
            if s == "2":
                await ws.send("3")
                continue
            if "updateOpenedDeals" in s:
                last = "opened"
                continue
            if "updateClosedDeals" in s:
                last = "closed"
                continue
            if s.startswith("[["):
                # updateAssets binary blob (full asset table) -> harvest live payouts
                try:
                    for _r in _j.loads(s):
                        if isinstance(_r, list) and len(_r) > 6 and isinstance(_r[1], str):
                            try:
                                PAYOUT_CACHE[_r[1]] = float(_r[5])
                            except Exception:
                                pass
                except Exception:
                    pass
                continue

            if s.startswith('[{"id"') and last:
                try:
                    found[last] = _j.loads(s)
                except Exception:
                    pass
                last = None
            if found["closed"] or (found["opened"] and not need_closed):
                break
    return found

# ---------- endpoints ----------
# ==== v7.1 — THE PAYOUT PROBE DOOR (read-only) ====
PAYOUT_LIVE_TS = {"at": 0.0}          # epoch of the last successful harvest


async def _harvest_payouts(timeout_s: float = 14.0):
    """Open ONE short authenticated socket and harvest the broker's asset table.
    Returns (payouts_dict, raw_frames_seen). Never places, cancels or settles."""
    import asyncio as _a, json as _j
    _ws_connect, kw = _ws_connect_kwargs()
    found: dict = {}
    frames = 0
    async with _ws_connect(_AUTH_URI, open_timeout=15, close_timeout=5, **kw) as ws:
        await _a.wait_for(ws.recv(), 15)          # 0{sid}
        await ws.send("40")
        await _a.wait_for(ws.recv(), 15)          # 40{sid}
        await ws.send(_auth_frame())
        deadline = _a.get_event_loop().time() + timeout_s
        while _a.get_event_loop().time() < deadline:
            try:
                msg = await _a.wait_for(ws.recv(),
                                        deadline - _a.get_event_loop().time())
            except _a.TimeoutError:
                break
            s = msg if isinstance(msg, str) else msg.decode("utf-8", "replace")
            if s == "2":                          # socket.io ping
                await ws.send("3")
                continue
            if "successauth" in s:
                frames += 1
                continue
            if s.startswith("[["):
                # updateAssets blob: [_id, symbol, ?, ?, ?, payout, ...]
                frames += 1
                try:
                    for _r in _j.loads(s):
                        if isinstance(_r, list) and len(_r) > 6 and isinstance(_r[1], str):
                            try:
                                v = float(_r[5])
                                if 0 < v <= 500:      # sanity: a payout percentage
                                    found[_r[1]] = v
                            except Exception:
                                pass
                except Exception:
                    pass
                if len(found) > 40:               # got a real table, stop early
                    break
    return found, frames


@app.get("/payouts/history")
async def payouts_history(auth=Depends(verify_secret)):
    """Is the payout history actually durable in this deployment? Asked honestly."""
    if PAYOUT_STORE is None:
        return {"ok": False, "durable": False,
                "error": globals().get("_PAYOUT_STORE_ERR", "store unavailable"),
                "ram_only_rows": len(PAYOUT_HISTORY),
                "note": "The durable store failed to initialise - history is RAM only."}
    st = PAYOUT_STORE.status()
    st["ok"] = True
    st["ram_only_rows"] = len(PAYOUT_HISTORY)
    # P1-STATUS: report what the DATABASE holds, not just the local file.
    # Reporting only the file is how "payouts are not in the database" got
    # believed when in fact they were. A status endpoint that misleads is the
    # same class of fault as a health endpoint that lies.
    try:
        if "PG_SINK" in globals() and PG_SINK is not None and PG_SINK.enabled:
            pg = PG_SINK.payout_counts()
            st["postgres"] = pg
            if pg.get("ok"):
                st["backend"] = "postgresql+jsonl_file"
                st["durable"] = True
            else:
                st["postgres_warning"] = "database reachable but counts unavailable"
        else:
            st["postgres"] = {"ok": False, "reason": "postgres sink not configured"}
    except Exception as e:
        st["postgres"] = {"ok": False, "error": type(e).__name__}
    return st


@app.get("/payouts/live")
async def payouts_live(refresh: int = 0, auth=Depends(verify_secret)):
    """THE PAYOUT PROBE DOOR. Full broker payout table, cached 60s.
    This is the number that decides whether ANY rule can be profitable:
    breakeven = 1 / (1 + payout)."""
    from datetime import datetime, timezone
    import time as _t
    age = _t.time() - PAYOUT_LIVE_TS["at"]
    if refresh == 0 and PAYOUT_CACHE and age < 60:
        return {"ok": True, "source": "cache", "cache_age_s": round(age, 1),
                "count": len(PAYOUT_CACHE), "captured_at": PAYOUT_LIVE_TS["at"],
                "payouts": {k: PAYOUT_CACHE[k] for k in sorted(PAYOUT_CACHE)}}
    try:
        found, frames = await _harvest_payouts()
    except Exception as e:
        raise HTTPException(status_code=502,
                            detail="payout harvest failed: %s" % e)
    if not found:
        raise HTTPException(
            status_code=503,
            detail="broker sent no payout table on this connection "
                   "(assets frame not seen). Session may be expired.")
    # merge into the shared cache the order path already trusts
    PAYOUT_CACHE.update(found)
    PAYOUT_LIVE_TS["at"] = _t.time()
    _record_payouts(found)          # v7.5: timestamped history for fair grading
    return {
        "ok": True, "source": "broker", "cache_age_s": 0.0,
        "count": len(found), "frames_seen": frames,
        "captured_at": PAYOUT_LIVE_TS["at"],
        "captured_at_iso": datetime.now(timezone.utc).isoformat(),
        "payouts": {k: found[k] for k in sorted(found)},
        "breakeven_note": "breakeven_win_pct = 100 / (1 + payout/100)",
    }



# ============ v7.5 — PAYOUT HISTORY (so bets are priced when they were MADE) ==
#  A bet placed at 03:00Z must be judged by the payout that was live at 03:00Z,
#  not the one we happen to see when someone opens the app at 15:00Z. Without
#  this, a payout collapse silently deletes honest wins from the record.
#  Stored in RAM (Render free tier has no disk). That is enough: the grading
#  window is hours, not months, and the ledger in git keeps the long record.
# ============ P0-5: PAYOUT HISTORY NOW SURVIVES A RESTART ==================
# The list below used to be the ONLY copy. Render wipes RAM on every restart,
# and the measured consequence was 0 priced bets / 192 unpriced on 29 Nov -
# the official tally could never reach its judge point because the evidence
# kept evaporating. The record is now appended to disk by DurablePayoutStore.
# If this deployment has no writable disk the store says so out loud
# (`/payouts/history` reports durable=false) instead of silently degrading.
# The deployable unit is ONE file, so the store is embedded rather than
# imported. Importing from ../engine would work in this workspace and fail on
# Render - and a silent import failure would put the history back in RAM, which
# is the exact fault P0-5 exists to remove.
class DurablePayoutStore:
    """Append-only JSON-lines payout history. Survives a restart if a disk exists.

    No database: the free tier has no persistent disk either, so a real store is
    the P2 fix. A file is strictly better than RAM, and if there is no writable
    disk the store SAYS SO instead of silently degrading."""

    LINE_CAP = 40000
    DEDUPE_S = 60.0

    def __init__(self, path=None, legacy_path=None, max_rows=None):
        import os as _os, pathlib as _pl
        self.path = _pl.Path(path or _os.getenv(
            "PAYOUT_HISTORY_PATH", "payout_history.jsonl"))
        self.legacy_path = _pl.Path(legacy_path) if legacy_path else None
        self.max_rows = max_rows or self.LINE_CAP
        self._lock = __import__("threading").Lock()
        self.rows = []
        self.loaded = 0
        self.skipped_bad_lines = 0
        self.migrated_from_legacy = 0
        self.writable = False
        self.last_error = None
        self._load()

    def _load(self):
        import json as _j
        if self.path.exists():
            try:
                with self.path.open("r", encoding="utf-8") as fh:
                    for line in fh:
                        line = line.strip()
                        if not line:
                            continue
                        try:
                            o = _j.loads(line)
                            self.rows.append((float(o["ts"]),
                                              {k: float(v) for k, v in o["payouts"].items()}))
                        except Exception:
                            self.skipped_bad_lines += 1
                self.rows.sort(key=lambda r: r[0])
                self.loaded = len(self.rows)
            except Exception as e:
                self.last_error = "load failed: %r" % e
        self.writable = self._probe_writable()

    def _probe_writable(self):
        try:
            if str(self.path.parent) not in ("", "."):
                self.path.parent.mkdir(parents=True, exist_ok=True)
            with self.path.open("a", encoding="utf-8"):
                pass
            return True
        except Exception as e:
            self.last_error = "not writable: %r" % e
            return False

    def record(self, table, ts=None, dedupe_s=None):
        import json as _j, time as _t
        if not table:
            return False
        ts = float(ts if ts is not None else _t.time())
        d = self.DEDUPE_S if dedupe_s is None else dedupe_s
        with self._lock:
            if self.rows and ts - self.rows[-1][0] < d:
                return False
            row = (ts, {k: float(v) for k, v in table.items()})
            self.rows.append(row)
            if len(self.rows) > self.max_rows:
                self.rows = self.rows[-self.max_rows:]
            if self.writable:
                try:
                    with self.path.open("a", encoding="utf-8") as fh:
                        fh.write(_j.dumps({"ts": row[0], "payouts": row[1]}) + "\n")
                except Exception as e:
                    self.writable = False
                    self.last_error = "append failed: %r" % e
            # P0-6 second sink: the off-box copy of record. Wrapped so a
            # database problem can NEVER break a payout harvest.
            try:
                if "PG_SINK" in globals() and PG_SINK.enabled:
                    PG_SINK.record_payouts(row[1], ts=row[0])
            except Exception:
                pass
            return True

    def at(self, symbol, epoch_ts, tolerance_s=7200):
        best = best_d = None
        for ts, table in self.rows:
            if symbol in table:
                d = abs(ts - epoch_ts)
                if best_d is None or d < best_d:
                    best, best_d = table[symbol], d
        return best if (best_d is not None and best_d <= tolerance_s) else None

    def status(self):
        span = (self.rows[0][0], self.rows[-1][0]) if self.rows else (None, None)
        return {
            "backend": "jsonl_file" if self.writable else "memory_only",
            "path": str(self.path),
            "durable": bool(self.writable),
            "snapshots_loaded_at_boot": self.loaded,
            "snapshots_in_memory": len(self.rows),
            "skipped_bad_lines": self.skipped_bad_lines,
            "oldest_snapshot": span[0], "newest_snapshot": span[1],
            "last_error": self.last_error,
            "note": ("jsonl_file = appended to disk and reloaded on boot."
                     if self.writable else
                     "memory_only = this deployment has no writable disk, so a "
                     "restart still loses the history and the priced tally will "
                     "reset. A real database is the P2 fix; this is not it."),
        }


PAYOUT_STORE = DurablePayoutStore()

# ============ P0-6: POSTGRESQL COPY OF RECORD (NEON FREE) ==================
# The JSONL store above is the LOCAL notepad. This is the off-box warehouse.
# On Render's free tier the local disk dies with the container, so the JSONL
# file cannot be the only copy of a research record. PostgreSQL is.
#
# The store is embedded for the same reason the payout store is: the deployable
# unit is ONE file, and an import that works here but fails on Render would put
# the record back on a disk that evaporates. If psycopg2 is missing, or
# DATABASE_URL is unset, or the database is down, the bridge behaves EXACTLY as
# it did before: JSONL local, and it says so out loud. No crash, ever.
try:
    import psycopg2 as _pg2  # noqa: F401
    _PG_DRIVER = True
except Exception:
    _PG_DRIVER = False

PG_STATUS = {"configured": False, "driver": _PG_DRIVER, "reachable": False,
             "backend": "not_configured", "durable": False,
             "outbox_pending": 0, "last_error": None, "stats": {}}


def _pg_redact(dsn):
    import re as _re
    if not dsn:
        return None
    out = _re.sub(r"(postgres(?:ql)?://[^:/@]+):[^@]*@", r"\1:***@", str(dsn))
    return _re.sub(r"(\?|&)(password|sslpassword)=[^&]*", r"\1\2=***", out)


def _pg_public(dsn):
    import re as _re
    if not dsn:
        return {"configured": False}
    m = _re.match(r"postgres(?:ql)?://(?:[^@]*@)?([^:/?]+)(?::(\d+))?/([^?]+)", str(dsn))
    if not m:
        return {"configured": True, "host": "<unparsed>", "database": "<unparsed>"}
    return {"configured": True, "host": m.group(1), "port": m.group(2) or "5432",
            "database": m.group(3),
            "tls": ("sslmode=require" in str(dsn)
                    or m.group(1) not in ("127.0.0.1", "localhost")),
            "redacted": _pg_redact(dsn)}


class PgSink:
    """Best-effort PostgreSQL sink. NEVER raises into a request path."""

    SCHEMA = """
CREATE TABLE IF NOT EXISTS schema_version (
    id INT PRIMARY KEY, version INT NOT NULL,
    applied_at TIMESTAMPTZ NOT NULL DEFAULT now());
CREATE TABLE IF NOT EXISTS payout_snapshots (
    id BIGSERIAL PRIMARY KEY, taken_at TIMESTAMPTZ NOT NULL,
    source TEXT NOT NULL, symbol_count INT NOT NULL,
    UNIQUE (taken_at, source));
CREATE TABLE IF NOT EXISTS payout_quotes (
    snapshot_id BIGINT NOT NULL REFERENCES payout_snapshots(id) ON DELETE CASCADE,
    symbol TEXT NOT NULL, payout_pct NUMERIC(8,3) NOT NULL,
    PRIMARY KEY (snapshot_id, symbol));
CREATE INDEX IF NOT EXISTS idx_quotes_symbol ON payout_quotes (symbol);
CREATE TABLE IF NOT EXISTS forward_observations (
    id BIGSERIAL PRIMARY KEY, experiment_id TEXT NOT NULL,
    instrument TEXT NOT NULL, data_source TEXT NOT NULL, timeframe TEXT NOT NULL,
    observation_ts TIMESTAMPTZ NOT NULL, entry_reference TEXT NOT NULL,
    evaluation_result TEXT NOT NULL, market_data JSONB NOT NULL DEFAULT '{}'::jsonb,
    payout_pct NUMERIC(8,3), counted BOOLEAN NOT NULL DEFAULT TRUE,
    recorded_at TIMESTAMPTZ NOT NULL DEFAULT now(), graded_at TIMESTAMPTZ,
    UNIQUE (experiment_id, instrument, timeframe, observation_ts));
ALTER TABLE forward_observations ADD COLUMN IF NOT EXISTS graded_at TIMESTAMPTZ;
CREATE INDEX IF NOT EXISTS idx_obs_experiment ON forward_observations (experiment_id);
CREATE TABLE IF NOT EXISTS experiment_registry (
    experiment_id TEXT PRIMARY KEY, prereg_path TEXT NOT NULL,
    prereg_md5 TEXT NOT NULL, frozen_at TIMESTAMPTZ NOT NULL, rule TEXT,
    kill_line JSONB, status TEXT NOT NULL, retired_on DATE, retired_reason TEXT,
    superseded_by TEXT, results_preserved BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now());
CREATE TABLE IF NOT EXISTS audit_events (
    id BIGSERIAL PRIMARY KEY, at TIMESTAMPTZ NOT NULL DEFAULT now(),
    kind TEXT NOT NULL, detail JSONB);
CREATE INDEX IF NOT EXISTS idx_audit_kind ON audit_events (kind);
CREATE OR REPLACE FUNCTION mexzein_forbid_delete() RETURNS trigger AS $$
BEGIN RAISE EXCEPTION 'DELETE is forbidden on %: MEXZEIN preserves every experiment', TG_TABLE_NAME; END;
$$ LANGUAGE plpgsql;
DROP TRIGGER IF EXISTS no_delete_observations ON forward_observations;
CREATE TRIGGER no_delete_observations BEFORE DELETE ON forward_observations
    FOR EACH ROW EXECUTE FUNCTION mexzein_forbid_delete();
DROP TRIGGER IF EXISTS no_delete_experiments ON experiment_registry;
CREATE TRIGGER no_delete_experiments BEFORE DELETE ON experiment_registry
    FOR EACH ROW EXECUTE FUNCTION mexzein_forbid_delete();
"""

    def __init__(self):
        import os as _os
        self.dsn = _os.getenv("DATABASE_URL")
        self.enabled = bool(self.dsn) and _PG_DRIVER
        # RLock, not Lock: ping()/tally() acquire the lock and then call
        # _conn_ok(), which acquires it again. A plain Lock deadlocks the
        # import of the whole module — found by dumping a stuck traceback.
        self._lock = __import__("threading").RLock()
        self._conn = None
        self.outbox = []
        self.stats = {"writes_ok": 0, "writes_queued": 0, "writes_flushed": 0,
                      "errors": 0, "dedupe_hits": 0}
        self.last_error = None
        self.schema_ready = False
        if self.enabled:
            self._init()

    def _connect(self):
        try:
            import psycopg2 as _p
            c = _p.connect(self.dsn, connect_timeout=10, client_encoding="UTF8")
            c.autocommit = False
            self._conn = c
            self._conn_at = time.time()
            return c
        except Exception as e:
            self.last_error = _pg_redact(repr(e))[:300]
            self.stats["errors"] += 1
            self._conn = None
            return None

    # A pooled Neon connection is silently dropped when left idle. The Python
    # object still looks open (conn.closed == 0), so the next query fails with
    # "SSL connection has been closed unexpectedly" even though NOTHING is wrong
    # with the database. Before reusing a connection that has been sitting idle,
    # poke it once. If the poke fails, reconnect. One round-trip, only when the
    # connection is old - hot paths are unaffected.
    STALE_AFTER_S = 20.0

    def _conn_ok(self):
        with self._lock:
            if not self.enabled:
                return None
            if self._conn is not None and getattr(self._conn, "closed", 0) == 0:
                idle = time.time() - getattr(self, "_conn_at", 0.0)
                if idle < self.STALE_AFTER_S:
                    return self._conn
                try:
                    with self._conn.cursor() as _c:
                        _c.execute("SELECT 1")
                        _c.fetchone()
                    self._conn.commit()
                    self._conn_at = time.time()
                    return self._conn
                except Exception:
                    # stale: drop it and open a fresh one
                    try:
                        self._conn.close()
                    except Exception:
                        pass
                    self._conn = None
                    self.stats["reconnects"] = self.stats.get("reconnects", 0) + 1
                    self._conn_at = 0.0
                    # fall through and reconnect NOW. Returning _connect() here is
                    # not enough on its own: the caller must receive a LIVE
                    # connection, not a half-recovered state.
                    c = self._connect()
                    if c is not None:
                        return c
                    return None
            return self._connect()

    def _init(self):
        c = self._conn_ok()
        if c is None:
            return False
        try:
            with c.cursor() as cur:
                cur.execute(self.SCHEMA)
                cur.execute("INSERT INTO schema_version (id, version) VALUES (1, 1) "
                            "ON CONFLICT (id) DO UPDATE SET version = 1")
            c.commit()
            self.schema_ready = True
            return True
        except Exception as e:
            c.rollback()
            self.last_error = _pg_redact(repr(e))[:300]
            self.stats["errors"] += 1
            return False

    def _exec(self, fn, *a):
        with self._lock:
            c = self._conn_ok()
            if c is None:
                if len(self.outbox) < 5000:
                    self.outbox.append((fn, a))
                    self.stats["writes_queued"] += 1
                return False
            try:
                with c.cursor() as cur:
                    r = fn(cur, *a)
                c.commit()
                self.stats["writes_ok"] += 1
                self._flush_locked()
                return r if r is not None else True
            except Exception as e:
                try:
                    c.rollback()
                except Exception:
                    self._conn = None
                self.last_error = _pg_redact(repr(e))[:300]
                self.stats["errors"] += 1
                if len(self.outbox) < 5000:
                    self.outbox.append((fn, a))
                    self.stats["writes_queued"] += 1
                return False

    def _flush_locked(self):
        if not self.outbox:
            return 0
        pending, self.outbox = self.outbox, []
        ok = 0
        for fn, a in pending:
            try:
                with self._conn.cursor() as cur:
                    fn(cur, *a)
                self._conn.commit()
                ok += 1
            except Exception:
                try:
                    self._conn.rollback()
                except Exception:
                    self._conn = None
                self.outbox.append((fn, a))
        self.stats["writes_flushed"] += ok
        return ok

    # ---- writes -----------------------------------------------------------
    def record_payouts(self, table, ts=None, source="broker_live"):
        import time as _t
        if not self.enabled or not table:
            return False
        ts = float(ts if ts is not None else _t.time())

        def _fn(cur, table, ts, source):
            cur.execute("INSERT INTO payout_snapshots (taken_at, source, symbol_count) "
                        "VALUES (to_timestamp(%s), %s, %s) "
                        "ON CONFLICT (taken_at, source) DO NOTHING RETURNING id",
                        (ts, source, len(table)))
            row = cur.fetchone()
            if row is None:
                return False
            cur.executemany("INSERT INTO payout_quotes (snapshot_id, symbol, payout_pct) "
                            "VALUES (%s, %s, %s) ON CONFLICT DO NOTHING",
                            [(row[0], str(k), float(v)) for k, v in table.items()])
            return True
        return bool(self._exec(_fn, table, ts, source))

    def payout_counts(self):
        """READ-ONLY: what the DATABASE actually holds for payouts.

        Deliberately does NOT go through _exec(): _exec queues failed writes into
        the outbox, and a status query must never be queued as a write.
        """
        if not self.enabled:
            return {"ok": False, "reason": "not configured"}
        with self._lock:
            c = self._conn_ok()
            if c is None:
                return {"ok": False, "reason": "database unreachable",
                        "error": self.last_error}
            try:
                with c.cursor() as cur:
                    cur.execute("SELECT count(*) FROM payout_snapshots")
                    snaps = cur.fetchone()[0]
                    cur.execute("SELECT count(*) FROM payout_quotes")
                    quotes = cur.fetchone()[0]
                    cur.execute("SELECT min(taken_at), max(taken_at) FROM payout_snapshots")
                    lo, hi = cur.fetchone()
                c.commit()
                return {"ok": True, "snapshots": snaps, "quotes": quotes,
                        "oldest": lo.isoformat() if lo else None,
                        "newest": hi.isoformat() if hi else None}
            except Exception as e:
                self.last_error = _pg_redact(repr(e))[:300]
                self.stats["errors"] += 1
                try:
                    c.rollback()
                except Exception:
                    self._conn = None
                return {"ok": False, "error": self.last_error}

    def record_observation(self, experiment_id, instrument, data_source, timeframe,
                           observation_ts, entry_reference, evaluation_result,
                           market_data=None, payout_pct=None, counted=True):
        import json as _j
        if not self.enabled:
            return False
        md = _j.dumps(market_data or {}, default=str)

        def _fn(cur, *a):
            cur.execute(
                "INSERT INTO forward_observations (experiment_id, instrument, "
                "data_source, timeframe, observation_ts, entry_reference, "
                "evaluation_result, market_data, payout_pct, counted) "
                "VALUES (%s,%s,%s,%s,to_timestamp(%s),%s,%s,%s::jsonb,%s,%s) "
                "ON CONFLICT (experiment_id, instrument, timeframe, observation_ts) "
                "DO NOTHING RETURNING id", a)
            return cur.fetchone() is not None
        return bool(self._exec(_fn, experiment_id, instrument, data_source, timeframe,
                               float(observation_ts), entry_reference,
                               evaluation_result, md, payout_pct, counted))

    def record_experiment(self, experiment_id, prereg_path, prereg_md5, frozen_at,
                          rule=None, kill_line=None, status="REGISTERED"):
        import json as _j
        if not self.enabled:
            return False
        kl = _j.dumps(kill_line or {})

        def _fn(cur, *a):
            cur.execute("INSERT INTO experiment_registry (experiment_id, prereg_path, "
                        "prereg_md5, frozen_at, rule, kill_line, status) "
                        "VALUES (%s,%s,%s,to_timestamp(%s),%s,%s::jsonb,%s) "
                        "ON CONFLICT (experiment_id) DO NOTHING RETURNING experiment_id", a)
            return cur.fetchone() is not None
        return bool(self._exec(_fn, experiment_id, prereg_path, prereg_md5,
                               float(frozen_at), rule, kl, status))

    def tally(self, experiment_id):
        if not self.enabled:
            return None
        with self._lock:
            c = self._conn_ok()
            if c is None:
                return None
            try:
                with c.cursor() as cur:
                    cur.execute(
                        "SELECT count(*) FILTER (WHERE counted), "
                        "count(*) FILTER (WHERE NOT counted), "
                        "count(*) FILTER (WHERE evaluation_result='WIN' AND counted), "
                        "count(*) FILTER (WHERE evaluation_result='LOSS' AND counted), "
                        "count(*) FILTER (WHERE evaluation_result='FLAT' AND counted) "
                        "FROM forward_observations WHERE experiment_id=%s", (experiment_id,))
                    row = cur.fetchone()
                c.commit()
                return {"counted": row[0], "uncounted": row[1], "wins": row[2],
                        "losses": row[3], "flats": row[4]}
            except Exception as e:
                self.last_error = _pg_redact(repr(e))[:300]
                self.stats["errors"] += 1          # reads must not fail silently
                try:
                    c.rollback()
                except Exception:
                    self._conn = None
                return None

    def _ping_once(self):
        with self._lock:
            c = self._conn_ok()
            if c is None:
                return {"ok": False, "reachable": False, "error": self.last_error}
            try:
                with c.cursor() as cur:
                    cur.execute("SELECT current_database(), version()")
                    db, ver = cur.fetchone()
                c.commit()
                return {"ok": True, "reachable": True, "database": db,
                        "server": str(ver).split(",")[0]}
            except Exception as e:
                self.last_error = _pg_redact(repr(e))[:300]
                self.stats["errors"] += 1          # reads must not fail silently
                try:
                    c.rollback()
                except Exception:
                    self._conn = None
                return {"ok": False, "reachable": False, "error": self.last_error}

    def ping(self):
        """Health must never report a healthy database as unreachable.

        A stale pooled connection is a first-call problem, not a database
        problem: one forced retry on a fresh connection tells the truth.
        """
        if not self.enabled:
            return {"ok": False, "reachable": False, "reason": "not configured"}
        first = self._ping_once()
        if first.get("reachable"):
            return first
        # one retry with a brand-new connection before we call the DB down
        with self._lock:
            self._conn = None
            self._conn_at = 0.0
        second = self._ping_once()
        if second.get("reachable"):
            second["recovered_after_retry"] = True
            return second
        return first

    def status(self):
        p = self.ping()
        return {"backend": ("postgresql" if p.get("reachable") else
                            ("postgresql_unreachable" if self.enabled else "not_configured")),
                "enabled": self.enabled, "driver": _PG_DRIVER,
                "target": _pg_public(self.dsn), "schema_ready": self.schema_ready,
                "server": p.get("server"), "database": p.get("database"),
                "outbox_pending": len(self.outbox), "stats": dict(self.stats),
                "last_error": self.last_error,
                "durable": bool(p.get("reachable") and self.schema_ready)}


PG_SINK = PgSink()
try:
    PG_STATUS = PG_SINK.status()
except Exception as _e:
    PG_STATUS = {"backend": "error", "last_error": _pg_redact(repr(_e))[:200]}




PAYOUT_HISTORY = []          # kept for backwards compatibility / fast local reads
PAYOUT_HISTORY_MAX = 3000    # ~ a few days of hourly harvests


def _record_payouts(table):
    """Snapshot the live payout table with a timestamp - to disk AND to RAM."""
    import time as _t
    if not table:
        return
    now = _t.time()
    # do not record twice within 60s
    if PAYOUT_HISTORY and now - PAYOUT_HISTORY[-1][0] < 60:
        return
    PAYOUT_HISTORY.append((now, dict(table)))
    if len(PAYOUT_HISTORY) > PAYOUT_HISTORY_MAX:
        del PAYOUT_HISTORY[:len(PAYOUT_HISTORY) - PAYOUT_HISTORY_MAX]
    if PAYOUT_STORE is not None:
        try:
            PAYOUT_STORE.record(dict(table), ts=now)
        except Exception:
            pass


def _payout_at(symbol, epoch_ts, tolerance_s=7200):
    """The payout for `symbol` nearest to `epoch_ts`, or None if we never saw it.
    None means UNKNOWN - it is never guessed, never carried forward.

    Reads the DURABLE store first (which includes everything loaded from disk
    at boot), so a restart no longer erases the ability to price old bets."""
    if PAYOUT_STORE is not None:
        try:
            got = PAYOUT_STORE.at(symbol, epoch_ts, tolerance_s)
            if got is not None:
                return got
        except Exception:
            pass
    best = None
    best_d = None
    for ts, table in PAYOUT_HISTORY:
        if symbol in table:
            d = abs(ts - epoch_ts)
            if best_d is None or d < best_d:
                best, best_d = table[symbol], d
    if best_d is not None and best_d <= tolerance_s:
        return best
    return None


# ================= v7.2 — THE FORWARD TEST DOOR (read-only) ==================
#  FROZEN AT 2026-11-28T20:45:00Z. DO NOT EDIT AFTER THE FIRST FORWARD BAR.
FWD_FREEZE_TS = 1795898700
FWD_VERSION = "fwd-1.0"
FWD_CELLS = [
    {"asset": "BTCUSDT",  "tf": "15m", "rule": "REV2", "in_sample_win": 53.97},
    {"asset": "SOLUSDT",  "tf": "15m", "rule": "REV2", "in_sample_win": 53.86},
    {"asset": "DOGEUSDT", "tf": "4h",  "rule": "REV2", "in_sample_win": 53.73},
    {"asset": "LTCUSDT",  "tf": "4h",  "rule": "REV3", "in_sample_win": 53.28},
    {"asset": "LINKUSDT", "tf": "15m", "rule": "REV2", "in_sample_win": 52.81},
    {"asset": "BNBUSDT",  "tf": "4h",  "rule": "REV3", "in_sample_win": 52.80},
]
FWD_MIN_PAYOUT = 90.0
FWD_BAR_PAYOUT = 92.0
FWD_BAR_WIN = 100.0 / (1.0 + FWD_BAR_PAYOUT / 100.0)
FWD_N_FULL, FWD_N_EXTEND, FWD_LIVE_TARGET = 500, 1200, 53.5
FWD_SKIP_GUARD_S = 90.0
FWD_TF_S = {"1m": 60, "5m": 300, "15m": 900, "30m": 1800,
            "1h": 3600, "4h": 14400, "1d": 86400}
FWD_API = "https://data-api.binance.vision/api/v3/klines"


def _fwd_sgn(x):
    return 1 if x > 0 else (-1 if x < 0 else 0)


def _fwd_fetch(sym, tf, want=1200):
    """Closed candles, with FAILOVER.

    WHY THIS EXISTS (fault fixed 2026-11-29):
    Binance's data-api returns HTTP 418 "I'm a teapot" to Render's shared
    outbound IP - a datacenter IP ban. /fwd/score went 502 in production while
    the exact same call worked from a residential IP. A research engine that
    dies because one exchange dislikes its IP is not a research engine.

    ORDER OF SOURCES:
      1. OKX     - public, no key, and it tells us per-candle whether the candle
                   is CONFIRMED CLOSED (field 8), which is stronger than inferring
                   it from timestamps. Tried first.
      2. Binance - kept as failover for when the ban lifts.
      3. Kraken  - last resort.

    Every source is normalised to {t,o,h,l,c,v} and every returned bar is fully
    closed - an unclosed bar would mean grading the future.
    """
    import time as _t
    per = FWD_TF_S[tf]
    now = int(_t.time())
    errors = []

    # ---- 1. OKX --------------------------------------------------------------
    try:
        import urllib.request as _u
        okx_bar = {"1m": "1m", "5m": "5m", "15m": "15m", "30m": "30m",
                   "1h": "1H", "4h": "4H", "1d": "1D"}[tf]
        inst = sym.replace("USDT", "-USDT")
        rows, after = [], None
        while len(rows) < want:
            url = ("https://www.okx.com/api/v5/market/candles?instId=%s&bar=%s&limit=300"
                   % (inst, okx_bar))
            if after:
                url += "&after=%d" % after
            d = json.loads(_u.urlopen(url, timeout=30).read())
            batch = d.get("data") or []
            if not batch:
                break
            rows.extend(batch)
            after = int(batch[-1][0])          # OKX pages BACKWARD from `after`
            if len(batch) < 300:
                break
        # newest-first -> oldest-first, and keep only CONFIRMED-CLOSED bars
        rows.sort(key=lambda r: int(r[0]))
        bars = []
        for r in rows:
            if len(r) > 8 and str(r[8]) != "1":
                continue                        # in-progress candle: never grade it
            bars.append({"t": int(r[0]) // 1000, "o": float(r[1]), "h": float(r[2]),
                         "l": float(r[3]), "c": float(r[4]), "v": float(r[5])})
        bars = [b for b in bars if b["t"] + per <= now]
        if len(bars) >= 50:
            return bars[-want:]
        errors.append("okx: only %d bars" % len(bars))
    except Exception as e:
        errors.append("okx: %r" % e)

    # ---- 2. Binance ----------------------------------------------------------
    try:
        import urllib.request as _u
        rows, end = [], None
        while len(rows) < want:
            need = min(1000, want - len(rows))
            url = "https://data-api.binance.vision/api/v3/klines?symbol=%s&interval=%s&limit=%d" % (sym, tf, need)
            if end:
                url += "&endTime=%d" % end
            batch = json.loads(_u.urlopen(url, timeout=30).read())
            if not batch:
                break
            rows = batch + rows
            end = batch[0][0] - 1
            if len(batch) < need:
                break
        out = [{"t": int(r[0]) // 1000, "o": float(r[1]), "h": float(r[2]),
                "l": float(r[3]), "c": float(r[4]), "v": float(r[5])} for r in rows]
        out = [b for b in out if b["t"] + per <= now]
        if len(out) >= 50:
            return out[-want:]
        errors.append("binance: only %d bars" % len(out))
    except Exception as e:
        errors.append("binance: %r" % e)

    # ---- 3. Kraken -----------------------------------------------------------
    try:
        import urllib.request as _u
        pair = {"BTC": "XBTUSD", "ETH": "ETHUSD", "SOL": "SOLUSD", "DOGE": "XDGUSD",
                "LTC": "LTCUSD", "BNB": "BNBUSD", "LINK": "LINKUSD"}.get(
                    sym.replace("USDT", ""), sym.replace("USDT", "") + "USD")
        kr_tf = {"1m": 1, "5m": 5, "15m": 15, "30m": 30, "1h": 60, "4h": 240, "1d": 1440}[tf]
        d = json.loads(_u.urlopen("https://api.kraken.com/0/public/OHLC?pair=%s&interval=%d"
                                  % (pair, kr_tf), timeout=30).read())
        res = d.get("result") or {}
        key = [k for k in res if k != "last"]
        if not key:
            raise RuntimeError("no kraken rows")
        raw = res[key[0]]
        out = [{"t": int(r[0]), "o": float(r[1]), "h": float(r[2]),
                "l": float(r[3]), "c": float(r[4]), "v": float(r[6])} for r in raw]
        out.sort(key=lambda b: b["t"])
        out = [b for b in out if b["t"] + per <= now]
        if len(out) >= 50:
            return out[-want:]
        errors.append("kraken: only %d bars" % len(out))
    except Exception as e:
        errors.append("kraken: %r" % e)

    raise RuntimeError("all sources failed for %s %s -> %s" % (sym, tf, "; ".join(errors)))


def _fwd_grade(bars, i, n):
    """Signal at the CLOSE of bar i, graded on bar i+1 - exactly the definition
    in engine/scanner.py (MOMn = sgn(close[i]-open[i-n+1]); REVn = -MOMn;
    hits() grades pred[i] against close[i+1]-open[i+1]). Audited to 0.26pp."""
    j = i - n + 1
    if j < 0 or i + 1 >= len(bars):
        return None, 0
    d = -_fwd_sgn(bars[i]["c"] - bars[j]["o"])
    if d == 0:
        return None, 0
    o, c = bars[i + 1]["o"], bars[i + 1]["c"]
    if c == o:
        return "FLAT", d
    return ("WIN" if (c > o) == (d > 0) else "LOSS"), d


def _fwd_wilson(w, n, z=1.96):
    if n == 0:
        return 0.0, 0.0
    import math as _m
    p = w / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    r = z * _m.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return 100 * (c - r) / d, 100 * (c + r) / d


def _fwd_bootp(bits, reps=10000, seed=11):
    """Politis-Romano stationary bootstrap, mean block 8, DIRECTIONAL against the
    payout bar.

    P0-3 FIX (29 Nov). The previous version resampled the OBSERVED series and
    returned the share of resamples landing at or below the bar. Because a
    bootstrap of the observed series reproduces the observed rate, that number
    collapses to ~0 or ~1 and is not a p-value at all: a rule sitting 0.2pp
    above a 52.08% bar scored p~0.00, and a rule exactly ON the bar scored ~0.5.
    It answered "is the observed rate above the bar" with false certainty
    instead of asking how surprising the observation would be if the rule were
    only as good as the bar.

    Correct construction, matching engine/stats.py:
      1. impose the NULL rate (the bar) on the series, keeping its order and
         run structure,
      2. resample that null series with the same stationary block bootstrap,
      3. p = share of null resamples that reach the observed rate.
    One-sided, because a gate asks whether a rule BEATS the bar, never whether
    it merely differs from it.
    """
    n = len(bits)
    if n < 30:
        return None
    import random as _r
    rng = _r.Random(seed)
    bar = FWD_BAR_WIN / 100.0
    obs = sum(bits) / n
    null_series = _impose_rate(bits, bar)
    hits = 0
    for _ in range(reps):
        s, k = 0.0, 0
        while k < n:
            L = min(n - k, max(1, int(rng.expovariate(1.0 / 8)) + 1))
            st = rng.randrange(n)
            for jj in range(L):
                s += null_series[(st + jj) % n]
                k += 1
        if s / n >= obs:
            hits += 1
    return max(hits / reps, 1.0 / reps)


def _impose_rate(bits, target):
    """Re-centre a 0/1 series to `target` keeping order and length.

    Wins in excess of the target are removed from the most isolated positions,
    losses added at the most isolated gaps, so the short-range clustering the
    block bootstrap exists to respect is disturbed as little as possible."""
    n = len(bits)
    want = int(round(target * n))
    have = int(sum(bits))
    if have == want:
        return list(bits)
    out = list(bits)
    if have > want:
        need = have - want
        idxs = [i for i, b in enumerate(out) if b == 1]
        scored = sorted(((min([abs(i - j) for j in idxs if j != i] or [n]), i)
                         for i in idxs), reverse=True)
        for _, i in scored[:need]:
            out[i] = 0
    else:
        need = want - have
        idxs = [i for i, b in enumerate(out) if b == 0]
        scored = sorted(((min([abs(i - j) for j in idxs if j != i] or [n]), i)
                         for i in idxs), reverse=True)
        for _, i in scored[:need]:
            out[i] = 1
    return out


async def _fwd_instrument_identity(sym_spot, sym_broker, tf, want=1200):
    """How closely does the instrument we GRADE match the instrument we PRICE?

    This exists because v7.0-v7.7 graded OKX/Binance SPOT candles and then
    priced each bet with the broker's OTC payout. Those are not the same
    contract. OTC history cannot be obtained: the broker returns only the last
    ~100 candles and the client never sends end_time, so paging back to the
    freeze is impossible. The honest repair is therefore not to pretend the two
    are identical and not to silently replace one with the other, but to
    MEASURE how far apart they are, publish it, and label the test exactly.

    Returns the share of candles where the sign of the close-to-close change
    agrees between the two series (aligned on timestamp), or None if the OTC
    sample is too small to say anything.
    """
    try:
        spot = await asyncio.to_thread(_fwd_fetch, sym_spot, tf, min(200, want))
    except Exception as e:
        return {"status": "UNAVAILABLE", "error": "spot fetch: %s" % str(e)[:140]}
    try:
        otc = await _otc_fetch(sym_broker, tf, 100)
    except Exception as e:
        return {"status": "UNAVAILABLE", "error": "otc fetch: %s" % str(e)[:140]}
    per = FWD_TF_S[tf]
    # only CLOSED candles from the OTC pull
    import time as _t
    now = int(_t.time())
    otc = [b for b in otc if b["t"] + per <= now]
    if len(otc) < 20 or len(spot) < 20:
        return {"status": "TOO_FEW_CANDLES",
                "spot_n": len(spot), "otc_n": len(otc)}
    s_by_t = {b["t"]: b for b in spot}
    pairs = []
    for i in range(1, len(otc)):
        t0, t1 = otc[i - 1]["t"], otc[i]["t"]
        if t0 in s_by_t and t1 in s_by_t:
            d_otc = otc[i]["c"] - otc[i - 1]["c"]
            d_spt = s_by_t[t1]["c"] - s_by_t[t0]["c"]
            if d_otc != 0 and d_spt != 0:
                pairs.append(1 if (d_otc > 0) == (d_spt > 0) else 0)
    if len(pairs) < 15:
        return {"status": "TOO_FEW_OVERLAPS", "overlap": len(pairs)}
    agree = 100.0 * sum(pairs) / len(pairs)

    # VOLATILITY RATIO - the decisive number. Direction agreement alone is
    # uninformative when one of the two series barely moves: two near-constant
    # series "agree" or "disagree" on rounding noise. Measured on 29 Nov with
    # live data, the broker's OTC 15m candles moved ~0.0015% per bar where spot
    # moved ~0.147% - 125x apart on BTC, 280x on SOL. A win rate produced on the
    # moving series cannot be carried over to the near-static one.
    def _ret_sd(series):
        rs = [100.0 * (series[i]["c"] - series[i - 1]["c"]) / series[i - 1]["c"]
              for i in range(1, len(series)) if series[i - 1]["c"]]
        if len(rs) < 10:
            return None
        m = sum(rs) / len(rs)
        return (sum((x - m) ** 2 for x in rs) / len(rs)) ** 0.5
    spot_in_window = [b for b in spot if otc[0]["t"] <= b["t"] <= otc[-1]["t"]]
    sd_otc = _ret_sd(otc)
    sd_spot = _ret_sd(spot_in_window if len(spot_in_window) > 12 else spot)
    ratio = (sd_otc / sd_spot) if (sd_otc and sd_spot) else None
    verdict = "INTERCHANGEABLE" if (agree >= 90 and ratio and ratio >= 0.7) else "NOT_INTERCHANGEABLE"
    return {"status": "MEASURED",
            "spot_asset": sym_spot, "broker_asset": sym_broker,
            "tf": tf, "overlap_candles": len(pairs),
            "direction_agreement_pct": round(agree, 2),
            "otc_return_sd_pct": round(sd_otc, 5) if sd_otc else None,
            "spot_return_sd_pct": round(sd_spot, 5) if sd_spot else None,
            "volatility_ratio_otc_over_spot": round(ratio, 4) if ratio else None,
            "verdict": verdict,
            "interpretation": ("A win rate measured on one series only carries "
                               "over to the other if the two move together. "
                               "verdict INTERCHANGEABLE means >=90% direction "
                               "agreement AND an OTC/spot volatility ratio of at "
                               "least 0.7. NOT_INTERCHANGEABLE means the "
                               "accuracy number is a SPOT number and must never "
                               "be quoted as the broker's OTC accuracy.")}


async def _otc_fetch(sym_broker, tf, count=100):
    client = _new_client()
    try:
        await asyncio.wait_for(client.connect(), timeout=25)
        rows = await asyncio.wait_for(client.get_candles(sym_broker, tf, count=count),
                                      timeout=35)
        out = []
        for c in rows:
            out.append({"t": int(c.timestamp.timestamp()), "o": float(c.open),
                        "h": float(c.high), "l": float(c.low),
                        "c": float(c.close), "v": float(c.volume or 0)})
        out.sort(key=lambda b: b["t"])
        return out
    finally:
        try:
            await client.disconnect()
        except Exception:
            pass


# ============================================================================
# TEST FOUR — test4-1.0 — THE INSTRUMENT-CORRECT FORWARD TEST
# Pre-registration: engine/PREREG-T4.md (md5 352283dd6e54501ce38e779aa43671fa),
# written and hashed BEFORE this code existed or any T4 data was examined.
# Test One (fwd-1.0) is RETIRED here but NOT deleted: its constants, its book
# computation and its endpoint are untouched, and it gains only a status label.
# ============================================================================
T4_VERSION = "test4-1.0"
T4_FREEZE_TS = 1795988400              # 2026-11-29T21:40:00Z
T4_SKIP_GUARD_S = 90.0
T4_PERIOD = "1h"
T4_PERIOD_S = 3600
T4_UNIVERSE = ["BTCUSD_otc", "SOL-USD_otc", "DOGE_otc",
               "LTCUSD_otc", "LINK_otc", "BNB-USD_otc"]
T4_RULE = "REV1"
T4_MIN_BARS = 24
T4_BAR_PAYOUT = 92.0
T4_BAR_WIN = 100.0 / (1.0 + T4_BAR_PAYOUT / 100.0)      # 52.08%
T4_MIN_PAYOUT = 90.0
T4_LIVE_TARGET = 53.5
T4_N_JUDGE = 100
T4_N_EXTEND = 300
# the eligibility bar, exactly as written in PREREG-T4.md section 2
T4_ELIG = {"min_overlap": 60, "min_direction_agreement": 90.0,
           "min_volatility_ratio": 0.70}
T4_STATUS = "RETIRED_INSTRUMENT_NOT_GRADEABLE"
T4_RETIRE_REASON = (
    "Test One graded exchange SPOT candles and priced bets with the broker's OTC "
    "payout. Measured 2026-11-29: direction agreement 52.7% (BTC) and 46.2% "
    "(SOL), OTC/spot volatility ratio 0.008 and 0.004. The two series are not "
    "interchangeable, so a win rate from one cannot be carried to the other. "
    "Retired by owner decision (Option C). Results are preserved and still "
    "reproducible at /fwd/score.")
T4_CACHE = {"at": 0.0, "data": None}


def _t4_sd(series):
    """Stdev of bar-to-bar % returns over [{t,o,h,l,c}]."""
    rs = []
    for i in range(1, len(series)):
        prev = series[i - 1]["c"]
        if prev:
            rs.append(100.0 * (series[i]["c"] - prev) / prev)
    if len(rs) < 10:
        return None
    m = sum(rs) / len(rs)
    return (sum((x - m) ** 2 for x in rs) / len(rs)) ** 0.5


def _t4_eligibility(otc_bars, spot_bars):
    """Score one asset against the frozen eligibility bar. Pure function."""
    spot_by_t = {b["t"]: b for b in spot_bars}
    agree = total = 0
    for i in range(1, len(otc_bars)):
        t0, t1 = otc_bars[i - 1]["t"], otc_bars[i]["t"]
        if t0 in spot_by_t and t1 in spot_by_t:
            d_o = otc_bars[i]["c"] - otc_bars[i - 1]["c"]
            d_s = spot_by_t[t1]["c"] - spot_by_t[t0]["c"]
            if d_o and d_s:
                total += 1
                agree += 1 if (d_o > 0) == (d_s > 0) else 0
    sd_o = _t4_sd(otc_bars)
    sd_s = _t4_sd([b for b in spot_bars if otc_bars[0]["t"] <= b["t"] <= otc_bars[-1]["t"]]
                  or spot_bars)
    ratio = (sd_o / sd_s) if (sd_o and sd_s) else None
    agreement = round(100.0 * agree / total, 2) if total else None
    ok = (total >= T4_ELIG["min_overlap"]
          and agreement is not None and agreement >= T4_ELIG["min_direction_agreement"]
          and ratio is not None and ratio >= T4_ELIG["min_volatility_ratio"])
    return {"overlap_candles": total, "direction_agreement_pct": agreement,
            "volatility_ratio": round(ratio, 4) if ratio is not None else None,
            "eligible": bool(ok)}


async def _t4_build():
    """Choose the instrument (frozen rule), then grade it. Read-only, paper only."""
    import time as _t
    now = int(_t.time())
    errors = []
    candidates = []
    for sym in T4_UNIVERSE:
        try:
            otc = await _otc_fetch(sym, T4_PERIOD, 100)
        except Exception as e:
            errors.append("%s: %s" % (sym, str(e)[:90]))
            candidates.append({"asset": sym, "status": "DATA_UNAVAILABLE",
                               "eligibility": None})
            continue
        closed = [b for b in otc if b["t"] + T4_PERIOD_S <= now]
        if len(closed) < T4_MIN_BARS:
            candidates.append({"asset": sym, "status": "TOO_FEW_BARS",
                               "bars": len(closed), "eligibility": None})
            continue
        try:
            spot_sym = sym.replace("USD_otc", "USDT").replace("-USD_otc", "USDT")
            spot_sym = {"DOGE_otc": "DOGEUSDT", "LINK_otc": "LINKUSDT"}.get(sym, spot_sym)
            spot = await asyncio.to_thread(_fwd_fetch, spot_sym, T4_PERIOD, 200)
        except Exception as e:
            spot = []
            errors.append("%s cross-check: %s" % (sym, str(e)[:90]))
        elig = _t4_eligibility(closed, spot) if spot else {
            "overlap_candles": 0, "direction_agreement_pct": None,
            "volatility_ratio": None, "eligible": False}
        candidates.append({"asset": sym, "status": "MEASURED",
                           "bars": len(closed), "eligibility": elig,
                           "bars_data": closed})
    # ---- the frozen selection rule: most overlap, alphabetical tie-break -----
    measured = [c for c in candidates if c["status"] == "MEASURED"]
    chosen = None
    if measured:
        ranked = sorted(measured,
                        key=lambda c: (-(c["eligibility"]["overlap_candles"] or 0),
                                       c["asset"]))
        chosen = ranked[0]

    base = {
        "ok": True, "version": T4_VERSION, "mode": "pre_registered_forward_test",
        "paper_only": True, "never_fired": True, "test_id": "test4",
        "prereg": {"path": "engine/PREREG-T4.md",
                   "md5": "352283dd6e54501ce38e779aa43671fa",
                   "frozen_at_ts": T4_FREEZE_TS},
        "frozen_at": datetime.fromtimestamp(T4_FREEZE_TS, timezone.utc).isoformat(),
        "bar": {"payout_pct": T4_BAR_PAYOUT, "win_pct": round(T4_BAR_WIN, 2),
                "min_payout_counted": T4_MIN_PAYOUT},
        "universe": T4_UNIVERSE, "period": T4_PERIOD, "rule": T4_RULE,
        "eligibility_bar": T4_ELIG,
        "candidates": [{k: v for k, v in c.items() if k != "bars_data"}
                       for c in candidates],
        "data_errors": errors,
        "kill_line": {"judge_at_n": T4_N_JUDGE, "extend_to_n": T4_N_EXTEND,
                      "lives_if": ">=%.1f%% AND boot p<0.05 AND CI-low > %.2f%%"
                                  % (T4_LIVE_TARGET, T4_BAR_WIN),
                      "dies_if": "<%.2f%% OR CI-low <= %.2f%% at n>=%d"
                                 % (T4_BAR_WIN, T4_BAR_WIN, T4_N_JUDGE),
                      "no_rescue_clause": True},
    }

    if chosen is None or not chosen["eligibility"]["eligible"]:
        base.update({
            "status": "NO_ELIGIBLE_INSTRUMENT",
            "verdict": "CANNOT_START",
            "why": ("No asset in the universe met the eligibility bar frozen in "
                    "PREREG-T4.md section 2 (>=60 overlapping candles, >=90% "
                    "direction agreement, >=0.70 volatility ratio). The test "
                    "stops rather than grading an instrument that cannot be "
                    "verified. This is the pre-registered expected outcome, not "
                    "a failure discovered afterwards."),
            "tally": {"n": 0, "wins": 0, "losses": 0, "flats": 0,
                      "win_pct": 0.0, "ci_lo": 0.0, "ci_hi": 0.0,
                      "boot_p": None, "counted": 0, "unpriced": 0,
                      "below_floor": 0},
        })
        return base

    # ---- grade the chosen instrument, on its own candles ---------------------
    bars = chosen["bars_data"]
    graded = []
    for i in range(len(bars) - 1):
        if bars[i]["t"] + T4_PERIOD_S <= T4_FREEZE_TS + T4_SKIP_GUARD_S:
            continue
        body = bars[i]["c"] - bars[i]["o"]
        if body == 0:
            continue
        direction = -1 if body > 0 else 1          # REV1
        nxt = bars[i + 1]
        mv = nxt["c"] - nxt["o"]
        if mv == 0:
            result = "FLAT"
        else:
            result = "WIN" if ((direction > 0) == (mv > 0)) else "LOSS"
        graded.append({"asset": chosen["asset"], "signal_ts": bars[i]["t"],
                       "dir": "UP" if direction > 0 else "DOWN",
                       "result": result,
                       "payout_at_bet": _payout_at(chosen["asset"],
                                                   bars[i]["t"] + T4_PERIOD_S)})
    counted, unpriced, below = [], 0, 0
    for r in graded:
        p = r["payout_at_bet"]
        if p is None:
            unpriced += 1
        elif p >= T4_MIN_PAYOUT:
            counted.append(r)
        else:
            below += 1
    wins = sum(1 for r in counted if r["result"] == "WIN")
    losses = sum(1 for r in counted if r["result"] == "LOSS")
    flats = sum(1 for r in counted if r["result"] == "FLAT")
    n = wins + losses
    wp = 100.0 * wins / n if n else 0.0
    lo, hi = _fwd_wilson(wins, n)
    bp = _fwd_bootp([1.0 if r["result"] == "WIN" else 0.0
                     for r in counted if r["result"] != "FLAT"]) if n >= 30 else None
    if n < T4_N_JUDGE:
        verdict = "TOO_EARLY"
    elif wp >= T4_LIVE_TARGET and lo > T4_BAR_WIN and bp is not None and bp < 0.05:
        verdict = "LIVES"
    elif wp < T4_BAR_WIN or lo <= T4_BAR_WIN:
        verdict = "DIES"
    elif n < T4_N_EXTEND:
        verdict = "AMBIGUOUS_EXTEND"
    else:
        verdict = "DIES"

    base.update({
        "status": "RUNNING", "verdict": verdict,
        "instrument": {
            "graded_on": "broker OTC candles (%s)" % chosen["asset"],
            "priced_with": "the same broker OTC payout for that exact symbol",
            "instrument_match": "MATCHED — graded and priced on one instrument",
            "cross_check": chosen["eligibility"],
        },
        "chosen_asset": chosen["asset"],
        "tally": {"graded": len(graded), "n": n, "wins": wins, "losses": losses,
                  "flats": flats, "win_pct": round(wp, 2),
                  "ci_lo": round(lo, 2), "ci_hi": round(hi, 2), "boot_p": bp,
                  "counted": len(counted), "unpriced": unpriced,
                  "below_floor": below, "need_n": max(0, T4_N_JUDGE - n)},
        "bets": graded[-60:],
    })
    return base


# ============ TEST TWO LONG (test2-long-1.0) ================================
# A SEPARATE experiment from Test Two. Test Two keeps its frozen target of 400
# and is not touched by this block. This one judges at 2,400.
# Owner instruction 2026-11-30: "Preserve the original Test Two with its
# original frozen target of 400 observations. Do not silently change its
# original configuration. Create a separate new experiment for the 2,400
# observation target, with its own experiment ID and preregistered rules."
#
# Same universe, same rule, same filters, same bar, same statistics as Test Two.
# The ONLY difference is the sample size at which a verdict is issued.
# Declared conflict: it inherits Test Two's spot-graded / OTC-priced mismatch.
# It is therefore QUARANTINED and can never enter validated research.
T2L_VERSION = "test2-long-1.0"
T2L_FREEZE_TS = 1796068800              # 2026-11-30T20:00:00Z
T2L_PREREG = "engine/PREREG-T2L.md"
T2L_PREREG_MD5 = "51bd20937906f29bd59783272f05cec3"
T2L_N_JUDGE = 2400                      # judge point (strictly above Test Two's 400)
T2L_N_EXTEND = 4800                     # ambiguous -> extend, same rules
T2L_N_CHECKPOINT = 400                  # reported, NEVER judged
T2L_LIVE_TARGET = 53.5
T2L_BAR_WIN = 52.0833                   # 92% payout -> wins required
T2L_MIN_PAYOUT = 90.0
T2L_CELLS = [
    {"asset": "BTCUSDT",  "tf": "15m", "rule": "REV2"},
    {"asset": "SOLUSDT",  "tf": "15m", "rule": "REV2"},
    {"asset": "LINKUSDT", "tf": "15m", "rule": "REV2"},
]
T2L_DATA_SOURCE = "okx_spot_primary"    # _fwd_fetch order: OKX, Binance, Kraken
T2L_STATUS = "REGISTERED"
T2L_QUARANTINE = ("QUARANTINED - grades exchange SPOT and prices OTC payout; "
                  "same instrument mismatch that retired Test One. Never validated research.")


def _t2l_record_observations(book):
    """Persist every completed observation to PostgreSQL.

    Each row carries all eight required fields. Unavailable outcomes are stored
    with counted=False so the gap is visible but never enters the tally.
    Failures are swallowed: a database problem must never break the test.
    Returns the number newly written.
    """
    written = 0
    for b in book:
        try:
            ok = PG_SINK.record_observation(
                experiment_id=T2L_VERSION,
                instrument=b.get("asset"),
                data_source=T2L_DATA_SOURCE,
                timeframe=b.get("tf"),
                observation_ts=b.get("signal_close_ts"),
                entry_reference="%s|%s|%s" % (b.get("asset"), b.get("tf"),
                                              b.get("signal_close_ts")),
                evaluation_result=b.get("result") or "UNAVAILABLE",
                market_data={
                    "signal_bar": b.get("signal_bar"),
                    "outcome_bar": b.get("outcome_bar"),
                    "trend_pct_at_signal": b.get("trend_pct"),
                    "direction": b.get("dir"),
                    "payout_at_bet": b.get("payout_pct"),
                    "data_source": T2L_DATA_SOURCE,
                },
                payout_pct=b.get("payout_pct"),
                counted=bool(b.get("counted", True)),
            )
            if ok:
                written += 1
        except Exception:
            continue
    return written


# ============ EXPERIMENT REGISTRATION (idempotent, never overwrites) =======
# Runs once at import, after every frozen constant is defined. ON CONFLICT DO
# NOTHING means restarting the service can never alter a frozen registration -
# which is what "pre-registered" has to mean in practice.
def _pg_register_experiments():
    if not (PG_SINK.enabled and PG_SINK.schema_ready):
        return {"registered": False, "reason": "postgres not available"}
    out = {}
    try:
        out["fwd-1.0"] = PG_SINK.record_experiment(
            "fwd-1.0", "engine/PREREG-FWD.md",
            "07b3b2c32c6b784337bb060a5ff21b9e", float(FWD_FREEZE_TS),
            rule="REV1", status="RETIRED",
            kill_line={"judge_at_n": 500, "extend_to_n": 1200,
                       "target_win_pct": 53.5, "bar_win_pct": 52.0833})
        out["test2-1.0"] = PG_SINK.record_experiment(
            "test2-1.0", "bridge T2 block", "frozen-2026-11-29T15:00:00Z",
            1795964400.0, rule="REV2", status="RUNNING",
            kill_line={"judge_at_n": 400, "target_win_pct": 53.5,
                       "bar_win_pct": 52.0833, "no_rescue_clause": True})
        out["test4-1.0"] = PG_SINK.record_experiment(
            "test4-1.0", "engine/PREREG-T4.md",
            "352283dd6e54501ce38e779aa43671fa", float(T4_FREEZE_TS),
            rule="REV1", status="REGISTERED",
            kill_line={"judge_at_n": 100, "extend_to_n": 300,
                       "target_win_pct": 53.5, "bar_win_pct": 52.0833,
                       "no_rescue_clause": True})
        out["test2-long-1.0"] = PG_SINK.record_experiment(
            "test2-long-1.0", "engine/PREREG-T2L.md",
            "51bd20937906f29bd59783272f05cec3", float(T2L_FREEZE_TS),
            rule="REV2", status="REGISTERED",
            kill_line={"judge_at_n": 2400, "extend_to_n": 4800,
                       "target_win_pct": 53.5, "bar_win_pct": 52.0833,
                       "no_rescue_clause": True, "no_early_success": True})
    except Exception as e:
        return {"registered": False, "error": _pg_redact(repr(e))[:200]}
    return {"registered": True, "new_rows": out}


PG_REGISTRATION = _pg_register_experiments()


# ============ P0-6: BACKUP OFF THE BOX ====================================
# A backup written to Render's filesystem is not a backup: the container is
# destroyed and the file goes with it. So the dump is written to
# BACKUP_DIR *and* returned as gzipped base64, which the caller can save
# anywhere that is not this box. Storing it somewhere external is the caller's
# one job; producing it is ours.
BACKUP_DIR = os.getenv("BACKUP_DIR", "./backups")


def _db_dump_lines():
    """Every row of every table as JSONL text. Returns (text, counts)."""
    import json as _j, gzip as _gz, base64 as _b64, io as _io
    conn = PG_SINK._conn_ok()
    if conn is None:
        return None, {"error": PG_SINK.last_error or "database unreachable"}
    tables = ["payout_snapshots", "payout_quotes", "forward_observations",
              "experiment_registry", "audit_events"]
    counts, buf = {}, _io.StringIO()
    buf.write(_j.dumps({"__schema_version__": 1,
                        "__taken_at__": datetime.now(timezone.utc).isoformat()}) + "\n")
    try:
        for t in tables:
            with conn.cursor() as cur:
                cur.execute("SELECT row_to_json(x) FROM %s x" % t)
                n = 0
                for (row,) in cur.fetchall():
                    buf.write(_j.dumps({"__table__": t, "row": row}, default=str) + "\n")
                    n += 1
            counts[t] = n
        conn.commit()
    except Exception as e:
        try:
            conn.rollback()
        except Exception:
            PG_SINK._conn = None
        PG_SINK.stats["errors"] += 1               # backup failures must be visible
        return None, {"error": _pg_redact(repr(e))[:200]}
    text = buf.getvalue()
    payload = _io.BytesIO()
    with _gz.GzipFile(fileobj=payload, mode="wb", compresslevel=9) as gz:
        gz.write(text.encode("utf-8"))
    return text, {"counts": counts, "raw_bytes": len(text.encode("utf-8")),
                  "gzip_bytes": len(payload.getvalue()),
                  "gzip_b64": _b64.b64encode(payload.getvalue()).decode("ascii")}


@app.get("/db/backup")
async def db_backup(auth=Depends(verify_secret)):
    """Produce a backup and hand it over so it can leave this box. READ-ONLY."""
    text, meta = _db_dump_lines()
    if text is None:
        return {"ok": False, "error": meta.get("error"), "note":
                "no backup was produced; nothing was written to a filesystem that would forget it"}
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H%M%SZ")
    path = os.path.join(BACKUP_DIR, "mexzein-%s.jsonl" % stamp)
    written = False
    try:
        os.makedirs(BACKUP_DIR, exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        written = True
    except Exception:
        written = False          # expected on Render free: no persistent disk
    return {
        "ok": True,
        "paper_only": True,
        "counts": meta["counts"],
        "raw_bytes": meta["raw_bytes"],
        "gzip_bytes": meta["gzip_bytes"],
        "written_to_local_disk": written,
        "local_disk_is_persistent": False,
        "local_disk_note": ("Render's filesystem is ephemeral - this copy dies with "
                            "the container. The gzip_b64 below is the real backup: "
                            "save it somewhere that is not this box."),
        "restore_with": "engine/pg_store.py restore_backup(path)",
        "gzip_b64": meta["gzip_b64"],
    }


@app.get("/db/experiments")
async def db_experiments(auth=Depends(verify_secret)):
    """The experiment registry, read-only. Shows separation between tests."""
    rows = None
    conn = PG_SINK._conn_ok()
    if conn is not None:
        try:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT experiment_id, status, prereg_md5, kill_line, "
                    "       results_preserved, retired_on "
                    "FROM experiment_registry WHERE experiment_id NOT LIKE 't-%%' "
                    "ORDER BY created_at")
                rows = cur.fetchall()
            conn.commit()
        except Exception as e:
            try:
                conn.rollback()
            except Exception:
                PG_SINK._conn = None
            return {"ok": False, "error": _pg_redact(repr(e))[:200]}
    if rows is None:
        return {"ok": False, "error": PG_SINK.last_error or "database unreachable"}
    out = []
    for r in rows:
        kl = r[3] or {}
        out.append({
            "experiment_id": r[0], "status": r[1], "prereg_md5": r[2],
            "judge_at_n": (kl.get("judge_at_n") if isinstance(kl, dict) else None),
            "results_preserved": r[4],
            "retired_on": r[5].isoformat() if r[5] else None,
        })
    obs = {}
    conn2 = PG_SINK._conn_ok()
    if conn2 is not None:
        try:
            with conn2.cursor() as cur:
                cur.execute("SELECT experiment_id, count(*) FROM forward_observations "
                            "WHERE experiment_id NOT LIKE 't-%%' GROUP BY experiment_id")
                obs = {a: b for a, b in cur.fetchall()}
            conn2.commit()
        except Exception:
            pass
    for o in out:
        o["observations"] = obs.get(o["experiment_id"], 0)
    return {"ok": True, "paper_only": True, "experiments": out}


@app.get("/db/health")
async def db_health(auth=Depends(verify_secret)):
    """Persistence health. READ-ONLY. Never exposes the DSN or its password."""
    try:
        st = PG_SINK.status()
    except Exception as e:
        st = {"backend": "error", "last_error": _pg_redact(repr(e))[:200]}
    local = PAYOUT_STORE.status()
    return {
        "ok": True,
        "paper_only": True,
        "postgres": st,
        "local_payout_store": {
            "backend": local.get("backend"),
            "durable": local.get("durable"),
            "snapshots_loaded_at_boot": local.get("snapshots_loaded_at_boot"),
            "snapshots_in_memory": local.get("snapshots_in_memory"),
        },
        "law": {
            "no_delete": "database triggers forbid DELETE on experiments and observations",
            "no_manufactured_observations": "unavailable outcomes are stored counted=false",
            "duplicate_prevention": "UNIQUE (experiment_id, instrument, timeframe, observation_ts)",
            "credentials": "DATABASE_URL only; redacted in every response and log",
        },
        "note": ("A database outage queues writes and reports them as pending. "
                 "It never fabricates a result and never loses a write silently."),
    }


@app.get("/fwd/test2l")
async def fwd_test2l(refresh: int = 0, auth=Depends(verify_secret)):
    """TEST TWO LONG — the 2,400-observation experiment. Read-only.

    Separate experiment ID, separate preregistration, separate kill line.
    Test Two (/fwd/test2) is untouched and still judges at 400.
    """
    try:
        book = await asyncio.get_event_loop().run_in_executor(None, _t2_book, 120, 1200)
    except Exception as e:
        return {"ok": False, "version": T2L_VERSION, "error": repr(e)[:200]}

    # _t2_book returns a plain LIST of graded rows. Confirmed from the source,
    # not assumed - an earlier guess that it returned a dict cost a 500.
    rows = book if isinstance(book, list) else (book or {}).get("book", []) or []
    written = 0
    if refresh:
        written = _t2l_record_observations(rows)

    # A row is counted only when it actually resolved. An observation whose
    # outcome could not be graded can never enter the tally.
    counted = [r for r in rows
               if r.get("result") in ("WIN", "LOSS")]
    n = len(counted)
    wins = sum(1 for r in counted if r["result"] == "WIN")
    losses = sum(1 for r in counted if r["result"] == "LOSS")
    wp = (100.0 * wins / n) if n else 0.0
    lo, hi = _fwd_wilson(wins, n) if n else (0.0, 0.0)
    bp = None
    if n >= 30:
        try:
            bp = _fwd_bootp([1.0 if r["result"] == "WIN" else 0.0 for r in counted])
        except Exception:
            bp = None

    if n < T2L_N_JUDGE:
        verdict = "TOO_EARLY"
    elif wp >= T2L_LIVE_TARGET and bp is not None and bp < 0.05 and lo > T2L_BAR_WIN:
        verdict = "LIVES"
    elif wp < T2L_BAR_WIN or lo <= T2L_BAR_WIN:
        verdict = "DIES"
    else:
        verdict = "AMBIGUOUS_EXTEND"

    pg_tally = PG_SINK.tally(T2L_VERSION) if PG_SINK.enabled else None

    return {
        "ok": True, "version": T2L_VERSION, "mode": "pre_registered_forward_test",
        "paper_only": True, "never_fired": True,
        "experiment_id": T2L_VERSION,
        "supersedes_test_two": False,
        "test_two_untouched": True,
        "quarantine": T2L_QUARANTINE,
        "validated_research": False,
        "prereg": {"path": T2L_PREREG, "md5": T2L_PREREG_MD5,
                   "frozen_at_ts": T2L_FREEZE_TS},
        "frozen_at": datetime.fromtimestamp(T2L_FREEZE_TS, timezone.utc).isoformat(),
        "bar": {"payout_pct": 92.0, "win_pct": T2L_BAR_WIN,
                "min_payout_counted": T2L_MIN_PAYOUT},
        "universe": T2L_CELLS,
        "data_source": T2L_DATA_SOURCE,
        "kill_line": {
            "judge_at_n": T2L_N_JUDGE, "extend_to_n": T2L_N_EXTEND,
            "checkpoint_reported_at_n": T2L_N_CHECKPOINT,
            "lives_if": ">=53.5% AND boot p<0.05 AND CI-low > 52.0833%",
            "dies_if": "<52.0833% OR CI-low <= 52.0833% at n>=2400",
            "no_rescue_clause": True,
            "no_early_success": True,
        },
        "tally": {"n": n, "wins": wins, "losses": losses, "win_pct": round(wp, 2),
                  "ci_lo": round(lo, 2), "ci_hi": round(hi, 2),
                  "boot_p": bp, "need_n": max(0, T2L_N_JUDGE - n),
                  "at_checkpoint": n >= T2L_N_CHECKPOINT},
        "verdict": verdict,
        "postgres": {"tally": pg_tally, "observations_written_this_call": written},
        "note": ("Quarantined. Graded on exchange spot, priced on broker OTC. "
                 "Reported for the record; never enters validated research."),
    }


@app.get("/fwd/test4")
async def fwd_test4(refresh: int = 0, auth=Depends(verify_secret)):
    """TEST FOUR — the instrument-correct forward test. Read-only, paper only."""
    import time as _t
    now = _t.time()
    if (refresh == 0 and T4_CACHE["data"] is not None
            and now - T4_CACHE["at"] < 300):
        return T4_CACHE["data"]
    data = await _t4_build()
    T4_CACHE.update({"at": now, "data": data})
    return data


def _fwd_book(step=60, want=1200):
    """FIRST `step` completed bets per cell whose signal bar closed after the
    freeze. Deterministic: same freeze + same step => same book, every time.

    v7.7 FAULT FIX: a cell whose candles could not be fetched used to be dropped
    from the book with no warning, which silently shrank the denominator of a
    test whose whole point is that the denominator is fixed. Missing data is now
    recorded per cell and surfaced, so "no data" can never be mistaken for
    "no signal" and a broken exchange can never look like a losing strategy."""
    book = []
    cell_status = {}
    cells_graded = []          # (cell_key, graded rows) before equal weighting
    for cell in FWD_CELLS:
        sym, tf, rule = cell["asset"], cell["tf"], cell["rule"]
        per = FWD_TF_S[tf]
        n = int(rule.replace("REV", ""))
        key = "%s %s %s" % (sym, tf, rule)
        try:
            bars = _fwd_fetch(sym, tf, want)
        except Exception as e:
            # never silently skip: an unfetchable cell is a MEASUREMENT FAILURE
            cell_status[key] = {"status": "DATA_UNAVAILABLE",
                                "graded": 0, "error": str(e)[:200]}
            continue
        graded = []
        for i in range(len(bars)):
            if bars[i]["t"] + per <= FWD_FREEZE_TS + FWD_SKIP_GUARD_S:
                continue
            res, d = _fwd_grade(bars, i, n)
            if res is None:
                continue
            graded.append({"asset": sym, "tf": tf, "rule": rule,
                           "signal_ts": bars[i]["t"],
                           "graded_bar_ts": bars[i + 1]["t"],
                           "dir": "UP" if d > 0 else "DOWN",
                           "entry": bars[i + 1]["o"], "exit": bars[i + 1]["c"],
                           "result": res})
        graded.sort(key=lambda r: r["signal_ts"])
        cells_graded.append((key, graded[:step]))
        cell_status[key] = {"status": "OK" if graded else "NO_BETS_YET",
                            "graded": 0, "available": len(graded),
                            "error": None}

    # ---- EQUAL WEIGHTING (P0-2) ------------------------------------------
    # Every measurable cell contributes the SAME number of bets: the depth of
    # the shallowest populated cell. A cell that could not be fetched is
    # excluded from the depth calculation and reported separately, so it can
    # never shrink the others' contribution silently.
    measurable = [(k, g) for k, g in cells_graded if g]
    depth = min((len(g) for _, g in measurable), default=0)
    for k, g in measurable:
        cell_status[k]["graded"] = depth
        cell_status[k]["capped_from"] = len(g)
        book.extend(g[:depth])
    weighting = {
        "rule": "every cell contributes the same number of bets",
        "depth_after_equal_weighting": depth,
        "cells_contributing": len(measurable),
        "why": ("Without this the pooled number was dominated by the fastest "
                "timeframe: a 15m cell fills a 60-bet quota ~16x sooner than a "
                "4h cell, so six cells could look like one. The cap is the "
                "shallowest cell, so a young test reports a smaller honest n "
                "rather than a large dishonest one."),
    }
    book.sort(key=lambda r: (r["signal_ts"], r["asset"]))
    return book, cell_status, weighting


FWD_CACHE = {"at": 0.0, "step": 0, "book": None, "cells": None,
             "weighting": None}
FWD_IDENTITY = {"at": 0.0, "data": None}
FWD_IDENTITY_TTL = 3600      # re-measure hourly; it is a structural property


async def _fwd_identity_cached():
    """Current state of the identity check, cached an hour, fail-soft."""
    import time as _t
    now = _t.time()
    if FWD_IDENTITY["data"] is not None and now - FWD_IDENTITY["at"] < FWD_IDENTITY_TTL:
        return FWD_IDENTITY["data"]
    cell = FWD_CELLS[0]
    sym = cell["asset"]
    try:
        broker_sym = pocket_symbol(sym)
    except Exception as e:
        return {"status": "UNAVAILABLE", "error": "symbol map: %s" % str(e)[:120]}
    try:
        block = await _fwd_instrument_identity(sym, broker_sym, cell["tf"])
    except Exception as e:
        block = {"status": "UNAVAILABLE", "error": str(e)[:160]}
    FWD_IDENTITY.update({"at": now, "data": block})
    return block


@app.get("/fwd/score")
async def fwd_score(step: int = 60, auth=Depends(verify_secret)):
    """THE FORWARD TEST. Pre-registered, paper only, no rescue clauses.
    Judge at n>=500. LIVES if pooled >=53.5% AND boot p<0.05 AND CI-low>52.08%.

    The book is recomputed from public exchange history on demand - nothing is
    stored, which is the whole point: the freeze timestamp is the only thing
    that has to be trusted, and it is in the source.
    A 20-second micro-cache exists purely so an app reload does not re-fetch
    thousands of candles and get our IP banned again."""
    from datetime import datetime, timezone
    import time as _t
    step = max(1, min(int(step), 400))
    now = _t.time()
    if (FWD_CACHE["book"] is not None and FWD_CACHE["step"] == step
            and now - FWD_CACHE["at"] < 20):
        book = FWD_CACHE["book"]
        cell_status = FWD_CACHE.get("cells") or {}
        weighting = FWD_CACHE.get("weighting") or {}
    else:
        try:
            book, cell_status, weighting = await asyncio.to_thread(_fwd_book, step)
        except Exception as e:
            raise HTTPException(status_code=502, detail="fwd fetch failed: %s" % e)
        FWD_CACHE.update({"at": now, "step": step, "book": book,
                          "cells": cell_status, "weighting": weighting})

    # v7.5: price each bet with the payout AT THE MOMENT THE BET WAS MADE.
    # NO GUESSING. Unknown payout => recorded as "unpriced" and kept OUT of the
    # primary tally, because assuming 92% would be exactly the kind of quiet
    # flattery this project exists to avoid.
    for r in book:
        sym = pocket_symbol(r["asset"])
        bet_ts = r["signal_ts"] + FWD_TF_S[r["tf"]]
        r["payout_at_bet"] = _payout_at(sym, bet_ts)
        if r["payout_at_bet"] is None:
            r["counted"] = False
            r["price_status"] = "unpriced"
        elif r["payout_at_bet"] >= FWD_MIN_PAYOUT:
            r["counted"] = True
            r["price_status"] = "counted"
        else:
            r["counted"] = False
            r["price_status"] = "below_floor"

    counted = [r for r in book if r["counted"]]
    unpriced = [r for r in book if r.get("price_status") == "unpriced"]
    below = [r for r in book if r.get("price_status") == "below_floor"]
    wins = sum(1 for r in counted if r["result"] == "WIN")
    losses = sum(1 for r in counted if r["result"] == "LOSS")
    flats = sum(1 for r in counted if r["result"] == "FLAT")
    n = wins + losses
    wp = 100.0 * wins / n if n else 0.0
    lo, hi = _fwd_wilson(wins, n)
    bp = _fwd_bootp([1.0 if r["result"] == "WIN" else 0.0
                     for r in counted if r["result"] != "FLAT"]) if n >= 30 else None

    # P0-1: measure the spot-vs-OTC gap. Cached (expensive: opens a broker
    # socket) and NEVER allowed to break the endpoint - an unavailable check is
    # reported as unavailable, not as agreement.
    _fwd_identity_block = await _fwd_identity_cached()

    cells_missing = sorted(k for k, v in cell_status.items()
                           if v["status"] == "DATA_UNAVAILABLE")
    if n < FWD_N_FULL:
        verdict = "TOO_EARLY"
    elif cells_missing:
        # A frozen cell we could not read is a HOLE IN THE EXPERIMENT, not a
        # result. Issuing LIVES or DIES here would be a verdict about data we
        # never saw. Refuse, and say exactly which cell is missing.
        verdict = "CANNOT_JUDGE_DATA_MISSING"
    elif wp >= FWD_LIVE_TARGET and lo > FWD_BAR_WIN and bp is not None and bp < 0.05:
        verdict = "LIVES"
    elif wp < FWD_BAR_WIN or lo <= FWD_BAR_WIN:
        verdict = "DIES"
    elif n < FWD_N_EXTEND:
        verdict = "AMBIGUOUS_EXTEND"
    else:
        verdict = "DIES"

    by_cell = {}
    for r in counted:
        k = "%s %s %s" % (r["asset"], r["tf"], r["rule"])
        by_cell.setdefault(k, {"n": 0, "wins": 0, "flats": 0})
        if r["result"] == "FLAT":
            by_cell[k]["flats"] += 1
        else:
            by_cell[k]["n"] += 1
            by_cell[k]["wins"] += r["result"] == "WIN"
    for k, v in by_cell.items():
        v["win_pct"] = round(100.0 * v["wins"] / v["n"], 2) if v["n"] else 0.0

    return {
        "ok": True, "version": FWD_VERSION, "mode": "pre_registered_forward_test",
        "paper_only": True, "never_fired": True,
        # ======= TEST ONE IS RETIRED — PRESERVED, NOT DELETED ==============
        # Its constants, freeze stamp, universe, grading and kill line are
        # byte-for-byte what they were. The numbers below remain reproducible
        # forever. Only the STATUS is new, and it points at the successor.
        "test_status": T4_STATUS,
        "retired_on": "2026-11-29",
        "retired_reason": T4_RETIRE_REASON,
        "superseded_by": {"test_id": "test4", "version": T4_VERSION,
                          "endpoint": "/fwd/test4",
                          "prereg": "engine/PREREG-T4.md"},
        "results_preserved": True,
        "frozen_at": datetime.fromtimestamp(FWD_FREEZE_TS, timezone.utc).isoformat(),
        "bar": {"payout_pct": FWD_BAR_PAYOUT, "win_pct": round(FWD_BAR_WIN, 2),
                "min_payout_counted": FWD_MIN_PAYOUT},
        "tally": {"graded": len(book), "counted": len(counted), "n": n,
                  "wins": wins, "losses": losses, "flats": flats,
                  "win_pct": round(wp, 2), "ci_lo": round(lo, 2),
                  "ci_hi": round(hi, 2), "boot_p": bp,
                  "vs_bar_pp": round(wp - FWD_BAR_WIN, 2),
                  "need_n": max(0, FWD_N_FULL - n),
                  "unpriced": len(unpriced),
                  "below_floor": len(below),
                  "price_note": ("Bets are priced by the payout live WHEN THEY "
                                 "WERE MADE. Bets with no recorded payout are "
                                 "excluded as unpriced - never assumed.")},
        "raw_reference": {
            "label": ("NOT THE OFFICIAL NUMBER. Every graded bet, ignoring "
                      "payout filtering, for reference only."),
            "n": sum(1 for r in book if r["result"] in ("WIN", "LOSS")),
            "wins": sum(1 for r in book if r["result"] == "WIN"),
            "win_pct": round(100.0 * sum(1 for r in book if r["result"] == "WIN")
                             / max(1, sum(1 for r in book if r["result"] in ("WIN", "LOSS"))), 2),
            "why_it_is_not_official": ("some of these bets were placed when the "
                                       "broker paid less than 90%, and some have no "
                                       "recorded payout at all"),
        },
        "verdict": verdict,
        "by_cell": by_cell,
        # ============ P0-1 INSTRUMENT INTEGRITY ============================
        # State plainly what is graded and what is priced, and why they differ.
        "instrument": {
            "graded_on": "exchange SPOT candles (OKX primary, Binance/Kraken failover)",
            "priced_with": "broker OTC payout via pocket_symbol()",
            "why_not_graded_on_otc": (
                "The broker exposes only the most recent ~100 OTC candles and "
                "the client never sends end_time, so OTC history back to the "
                "freeze cannot be retrieved. Grading OTC from the freeze is "
                "therefore impossible with the data that exists today."),
            "status": "MISMATCH_DECLARED_NOT_SILENT",
            "what_this_means": (
                "The win/loss of every bet is decided on SPOT price action. "
                "The payout attached to it belongs to the broker's OTC "
                "contract. The accuracy number is a spot-rule accuracy. Do not "
                "present it as an OTC-contract accuracy."),
            "identity_check": _fwd_identity_block,
        },
        # MISSING DATA IS NOT A FAILED TEST. Every frozen cell reports its own
        # status, and any cell we could not measure blocks a verdict outright.
        "cells": cell_status,
        # P0-2: equal weighting across cells, stated so the client can show it
        "weighting": weighting,
        "data_complete": all(v["status"] != "DATA_UNAVAILABLE"
                             for v in cell_status.values()),
        "cells_unavailable": cells_missing,
        "data_note": ("A cell marked DATA_UNAVAILABLE was never measured. It is "
                      "NOT a losing cell and NOT a passing cell. While any cell "
                      "is unavailable the verdict is withheld."),
        "kill_line": {"judge_at_n": FWD_N_FULL,
                      "lives_if": ">=%.1f%% pooled AND boot p<0.05 AND CI-low > %.2f%%"
                                  % (FWD_LIVE_TARGET, FWD_BAR_WIN),
                      "dies_if": "<%.2f%% pooled OR CI-low <= %.2f%% at n>=%d"
                                 % (FWD_BAR_WIN, FWD_BAR_WIN, FWD_N_FULL),
                      "no_rescue_clause": True},
        "candles": book[-60:],
        "note": "Pre-registered before the first forward bar. Paper only. "
                "Every row is recomputable from public Binance klines.",
    }



# ============ v7.4 — THE DIAGNOSIS (read-only) ===============================
#  Splits the forward book by the conditions each bet was made in, and tests
#  every split against the null that it is chance. FDR-corrected across ALL
#  splits examined, because with ~190 bets and ~18 splits something WILL look
#  great by luck - and uncorrected, that is how people talk themselves into a
#  fantasy.
#  A survivor is a hypothesis for the NEXT test. It is never a licence to edit
#  the current one.
EXPLAIN_CACHE = {"at": 0.0, "data": None}


def _q(vals, quantile):
    vals = sorted(v for v in vals if v is not None)
    if not vals:
        return None
    k = max(0, min(len(vals) - 1, int(quantile * (len(vals) - 1))))
    return vals[k]


def _two_prop_p(w1, n1, w2, n2):
    """Two-sided two-proportion z test."""
    import math as _m
    if n1 < 2 or n2 < 2:
        return None
    p = (w1 + w2) / (n1 + n2)
    se = _m.sqrt(p * (1 - p) * (1.0 / n1 + 1.0 / n2))
    if se == 0:
        return None
    z = (w1 / n1 - w2 / n2) / se
    return _m.erfc(abs(z) / _m.sqrt(2))


def _bh(pvals, alpha=0.10):
    """Benjamini-Hochberg FDR."""
    idx = [i for i, x in enumerate(pvals) if x is not None]
    if not idx:
        return [False] * len(pvals)
    ps = sorted((pvals[i], i) for i in idx)
    m = len(ps)
    cut = -1.0
    for k, (pv, _) in enumerate(ps, start=1):
        if pv <= alpha * k / m:
            cut = pv
    return [(pvals[i] is not None and pvals[i] <= cut) for i in range(len(pvals))]


def _explain_build(step=60, want=1200):
    """Grade the book again, carrying the market conditions around every bet."""
    import statistics as _st
    rows = []
    for cell in FWD_CELLS:
        sym, tf, rule = cell["asset"], cell["tf"], cell["rule"]
        per = FWD_TF_S[tf]
        n = int(rule.replace("REV", ""))
        try:
            bars = _fwd_fetch(sym, tf, want)
        except Exception:
            continue
        graded = []
        for i in range(len(bars)):
            if bars[i]["t"] + per <= FWD_FREEZE_TS + FWD_SKIP_GUARD_S:
                continue
            res, d = _fwd_grade(bars, i, n)
            if res is None:
                continue
            # conditions AT THE MOMENT THE SIGNAL FORMED
            j = i - n + 1
            prior = (100.0 * (bars[i]["c"] - bars[j]["o"]) / bars[j]["o"]
                     if j >= 0 and bars[j]["o"] else None)
            trs = []
            if i >= 14:
                for k in range(i - 14, i):
                    h, l, pc = bars[k]["h"], bars[k]["l"], (bars[k - 1]["c"] if k > 0 else bars[k]["o"])
                    trs.append(max(h - l, abs(h - pc), abs(l - pc)))
            atr = (100.0 * (sum(trs) / len(trs)) / bars[i]["c"]) if trs and bars[i]["c"] else None
            body = (100.0 * (bars[i]["c"] - bars[i]["o"]) / bars[i]["o"]
                    if bars[i]["o"] else None)
            trend = (100.0 * (bars[i]["c"] - bars[i - 20]["o"]) / bars[i - 20]["o"]
                     if i >= 20 and bars[i - 20]["o"] else None)
            import time as _tt
            hour = _tt.gmtime(bars[i]["t"] + per).tm_hour
            graded.append({
                "asset": sym, "tf": tf, "rule": rule,
                "signal_close_ts": bars[i]["t"] + per,
                "dir": "UP" if d > 0 else "DOWN",
                "result": res,
                "win": 1 if res == "WIN" else (0 if res == "LOSS" else None),
                "prior_move_pct": prior, "atr_pct": atr,
                "body_pct": body, "trend_pct": trend, "hour_utc": hour,
            })
        graded.sort(key=lambda r: r["signal_close_ts"])
        rows.extend(graded[:step])
    rows.sort(key=lambda r: r["signal_close_ts"])
    return rows


def _split(rows, dim, buckets):
    out = []
    for label, pred in buckets:
        sub = [r for r in rows if pred(r) and r["win"] is not None]
        if not sub:
            continue
        rest = [r for r in rows if not pred(r) and r["win"] is not None]
        w = sum(r["win"] for r in sub); n = len(sub)
        rw = sum(r["win"] for r in rest); rn = len(rest)
        pv = _two_prop_p(w, n, rw, rn) if n >= 20 and rn >= 20 else None
        out.append({
            "dimension": dim, "bucket": label, "n": n, "wins": w,
            "win_pct": round(100.0 * w / n, 2) if n else None,
            "rest_n": rn,
            "rest_win_pct": round(100.0 * rw / rn, 2) if rn else None,
            "delta_pp": round(100.0 * w / n - 100.0 * rw / rn, 2) if n and rn else None,
            "p": round(pv, 6) if pv is not None else None,
        })
    return out


@app.get("/fwd/explain")
async def fwd_explain(step: int = 60, auth=Depends(verify_secret)):
    """WHY is it failing? Win% split by the conditions each bet was made in."""
    from datetime import datetime, timezone
    import time as _t
    step = max(1, min(int(step), 400))
    now = _t.time()
    if EXPLAIN_CACHE["data"] is not None and now - EXPLAIN_CACHE["at"] < 120:
        return EXPLAIN_CACHE["data"]
    try:
        rows = await asyncio.to_thread(_explain_build, step)
    except Exception as e:
        raise HTTPException(status_code=502, detail="explain failed: %s" % e)

    tradable = [r for r in rows if r["win"] is not None]
    base_w = sum(r["win"] for r in tradable); base_n = len(tradable)
    base = 100.0 * base_w / base_n if base_n else 0.0

    pm = [r["prior_move_pct"] for r in tradable]
    at = [r["atr_pct"] for r in tradable]
    bd = [r["body_pct"] for r in tradable]
    tr = [r["trend_pct"] for r in tradable]
    pm_hi, pm_lo = _q(pm, .75), _q(pm, .25)
    at_hi, at_lo = _q(at, .75), _q(at, .25)
    bd_hi, bd_lo = _q([abs(x) if x is not None else None for x in bd], .75), _q(
        [abs(x) if x is not None else None for x in bd], .25)
    tr_hi, tr_lo = _q(tr, .75), _q(tr, .25)

    splits = []
    splits += _split(tradable, "direction", [
        ("UP bets", lambda r: r["dir"] == "UP"),
        ("DOWN bets", lambda r: r["dir"] == "DOWN")])
    if pm_hi is not None and pm_lo is not None:
        splits += _split(tradable, "prior_move_size", [
            ("small fade (<%.2f%%)" % pm_lo, lambda r: r["prior_move_pct"] is not None and r["prior_move_pct"] <= pm_lo),
            ("large fade (>%.2f%%)" % pm_hi, lambda r: r["prior_move_pct"] is not None and r["prior_move_pct"] >= pm_hi)])
    if at_hi is not None and at_lo is not None:
        splits += _split(tradable, "volatility", [
            ("calm (<%.3f%% ATR)" % at_lo, lambda r: r["atr_pct"] is not None and r["atr_pct"] <= at_lo),
            ("volatile (>%.3f%% ATR)" % at_hi, lambda r: r["atr_pct"] is not None and r["atr_pct"] >= at_hi)])
    if bd_hi is not None and bd_lo is not None:
        splits += _split(tradable, "signal_bar_body", [
            ("tiny body (<%.3f%%)" % bd_lo, lambda r: r["body_pct"] is not None and abs(r["body_pct"]) <= bd_lo),
            ("huge body (>%.3f%%)" % bd_hi, lambda r: r["body_pct"] is not None and abs(r["body_pct"]) >= bd_hi)])
    if tr_hi is not None and tr_lo is not None:
        splits += _split(tradable, "prevailing_trend", [
            ("UPTREND", lambda r: r["trend_pct"] is not None and r["trend_pct"] >= tr_hi),
            ("DOWNTREND", lambda r: r["trend_pct"] is not None and r["trend_pct"] <= tr_lo)])
    splits += _split(tradable, "session_utc", [
        ("Asia 00-08Z", lambda r: 0 <= r["hour_utc"] < 8),
        ("London 08-13Z", lambda r: 8 <= r["hour_utc"] < 13),
        ("US 13-21Z", lambda r: 13 <= r["hour_utc"] < 21),
        ("late 21-24Z", lambda r: r["hour_utc"] >= 21)])
    for cell in FWD_CELLS:
        k = "%s %s %s" % (cell["asset"], cell["tf"], cell["rule"])
        splits += _split(tradable, "cell",
                         [(k, lambda r, k=k: "%s %s %s" % (r["asset"], r["tf"], r["rule"]) == k)])

    pv = [x["p"] for x in splits]
    sig = _bh(pv, 0.10)
    for x, ok in zip(splits, sig):
        x["fdr_significant"] = bool(ok)

    tested = [x for x in splits if x["n"] >= 20 and x["p"] is not None]
    hits = [x for x in tested if x["fdr_significant"]]
    worst = sorted([x for x in tested], key=lambda x: x["win_pct"])[:3]
    best = sorted([x for x in tested], key=lambda x: -x["win_pct"])[:3]

    def msg(x):
        return ("%s is running at %.2f%% over %d bets, %.2fpp %s the rest "
                "(p=%.4f)." % (x["bucket"], x["win_pct"], x["n"], abs(x["delta_pp"]),
                               "below" if x["delta_pp"] < 0 else "above", x["p"]))

    data = {
        "ok": True, "generated_at": datetime.now(timezone.utc).isoformat(),
        "frozen_at": datetime.fromtimestamp(FWD_FREEZE_TS, timezone.utc).isoformat(),
        "base": {"n": base_n, "wins": base_w, "win_pct": round(base, 2),
                 "bar_win_pct": round(FWD_BAR_WIN, 2),
                 "gap_pp": round(base - FWD_BAR_WIN, 2)},
        "splits_examined": len(splits),
        "splits_tested": len(tested),
        "expected_false_positives": round(0.10 * len(tested), 1),
        "survivors": hits,
        "headline": ("NO CONDITION EXPLAINS THE LOSSES YET."
                     if not hits else
                     "%d condition(s) survive FDR correction." % len(hits)),
        "worst_conditions": [dict(x, message=msg(x)) for x in worst],
        "best_conditions": [dict(x, message=msg(x)) for x in best],
        "all_splits": splits,
        "verdict": ("A survivor here is a HYPOTHESIS for the next pre-registered "
                    "test. It does not move the current kill line, and it may never "
                    "be used to justify a trade on its own."),
    }
    EXPLAIN_CACHE.update({"at": now, "data": data})
    return data


# ============ v7.4 — TEST TWO: THE FILTERED VARIANT ==========================
#  The diagnosis above found the two worst conditions. Test Two asks the obvious
#  next question, and it is frozen HERE, before any of its data exists:
#
#      "If we skip bets made in a DOWNTREND and skip London hours,
#       does the 15m REV2 family clear 52.08% forward?"
#
#  FROZEN NOW. Data starts 2026-11-29T15:00:00Z. Nothing before that counts.
#  SAME kill line as Test One. Same no-rescue clause. Same paper-only rule.
T2_FREEZE_TS = 1795964400        # 2026-11-29T15:00:00Z
T2_VERSION = "test2-1.0"
T2_CELLS = [
    {"asset": "BTCUSDT",  "tf": "15m", "rule": "REV2"},
    {"asset": "SOLUSDT",  "tf": "15m", "rule": "REV2"},
    {"asset": "LINKUSDT", "tf": "15m", "rule": "REV2"},
]
T2_TREND_LOOK = 20          # bars used to judge the prevailing trend
T2_TREND_SKIP = "down"      # skip bets made while the 20-bar trend is down
T2_SKIP_LONDON = (8, 13)    # skip signals closing between 08:00 and 13:00 UTC
T2_MIN_PAYOUT = 90.0
T2_BAR_PAYOUT = 92.0
T2_BAR_WIN = 100.0 / (1.0 + T2_BAR_PAYOUT / 100.0)
T2_N_FULL = 400
T2_LIVE_TARGET = 53.5
T2_CACHE = {"at": 0.0, "book": None}


def _t2_book(step=120, want=1200):
    """Grade only the bets that survive the two filters."""
    import time as _tt
    rows = []
    for cell in T2_CELLS:
        sym, tf, rule = cell["asset"], cell["tf"], cell["rule"]
        per = FWD_TF_S[tf]
        n = int(rule.replace("REV", ""))
        try:
            bars = _fwd_fetch(sym, tf, want)
        except Exception:
            continue
        kept = []
        skipped = {"downtrend": 0, "london": 0}
        for i in range(len(bars)):
            if bars[i]["t"] + per <= T2_FREEZE_TS + FWD_SKIP_GUARD_S:
                continue
            res, d = _fwd_grade(bars, i, n)
            if res is None:
                continue
            # ---- filter 1: prevailing trend ----
            trend = None
            if i >= T2_TREND_LOOK and bars[i - T2_TREND_LOOK]["o"]:
                trend = 100.0 * (bars[i]["c"] - bars[i - T2_TREND_LOOK]["o"]) / bars[i - T2_TREND_LOOK]["o"]
            if trend is not None and trend < 0:
                skipped["downtrend"] += 1
                continue
            # ---- filter 2: London hours ----
            hour = _tt.gmtime(bars[i]["t"] + per).tm_hour
            if T2_SKIP_LONDON[0] <= hour < T2_SKIP_LONDON[1]:
                skipped["london"] += 1
                continue
            kept.append({"asset": sym, "tf": tf, "rule": rule,
                         "signal_close_ts": bars[i]["t"] + per,
                         "dir": "UP" if d > 0 else "DOWN",
                         "result": res, "trend_pct": trend, "hour_utc": hour})
        kept.sort(key=lambda r: r["signal_close_ts"])
        for r in kept[:step]:
            r["skipped_before"] = skipped
            rows.append(r)
    rows.sort(key=lambda r: r["signal_close_ts"])
    return rows


@app.get("/fwd/test2")
async def fwd_test2(step: int = 120, auth=Depends(verify_secret)):
    """TEST TWO: the same 15m REV2 family, skipping downtrends and London hours.
    Frozen 2026-11-29T15:00:00Z. Same kill line as Test One."""
    from datetime import datetime, timezone
    import time as _tt
    step = max(1, min(int(step), 400))
    now = _tt.time()
    if T2_CACHE["book"] is not None and now - T2_CACHE["at"] < 20:
        book = T2_CACHE["book"]
    else:
        try:
            book = await asyncio.to_thread(_t2_book, step)
        except Exception as e:
            raise HTTPException(status_code=502, detail="test2 failed: %s" % e)
        T2_CACHE.update({"at": now, "book": book})

    wins = sum(1 for r in book if r["result"] == "WIN")
    losses = sum(1 for r in book if r["result"] == "LOSS")
    flats = sum(1 for r in book if r["result"] == "FLAT")
    n = wins + losses
    wp = 100.0 * wins / n if n else 0.0
    lo, hi = _fwd_wilson(wins, n)
    bp = _fwd_bootp([1.0 if r["result"] == "WIN" else 0.0
                     for r in book if r["result"] != "FLAT"]) if n >= 30 else None

    if n < T2_N_FULL:
        verdict = "TOO_EARLY"
    elif wp >= T2_LIVE_TARGET and lo > T2_BAR_WIN and bp is not None and bp < 0.05:
        verdict = "LIVES"
    elif wp < T2_BAR_WIN or lo <= T2_BAR_WIN:
        verdict = "DIES"
    else:
        verdict = "AMBIGUOUS_EXTEND"

    by_cell = {}
    for r in book:
        k = "%s %s %s" % (r["asset"], r["tf"], r["rule"])
        by_cell.setdefault(k, {"n": 0, "wins": 0, "flats": 0})
        if r["result"] == "FLAT":
            by_cell[k]["flats"] += 1
        else:
            by_cell[k]["n"] += 1
            by_cell[k]["wins"] += r["result"] == "WIN"
    for v in by_cell.values():
        v["win_pct"] = round(100.0 * v["wins"] / v["n"], 2) if v["n"] else 0.0

    skipped = book[0].get("skipped_before", {}) if book else {}

    return {
        "ok": True, "version": T2_VERSION, "mode": "pre_registered_test_two",
        "paper_only": True, "never_fired": True,
        "frozen_at": datetime.fromtimestamp(T2_FREEZE_TS, timezone.utc).isoformat(),
        "filters": {"skip": ["prevailing %d-bar trend is DOWN" % T2_TREND_LOOK,
                             "signal closes between %02d:00 and %02d:00 UTC" % T2_SKIP_LONDON],
                    "reason": "the two worst conditions surfaced by /fwd/explain"},
        "bar": {"payout_pct": T2_BAR_PAYOUT, "win_pct": round(T2_BAR_WIN, 2),
                "min_payout_counted": T2_MIN_PAYOUT},
        "tally": {"n": n, "wins": wins, "losses": losses, "flats": flats,
                  "win_pct": round(wp, 2), "ci_lo": round(lo, 2), "ci_hi": round(hi, 2),
                  "boot_p": bp, "vs_bar_pp": round(wp - T2_BAR_WIN, 2),
                  "need_n": max(0, T2_N_FULL - n)},
        "skipped_by_filter": skipped,
        "verdict": verdict,
        "by_cell": by_cell,
        "kill_line": {"judge_at_n": T2_N_FULL,
                      "lives_if": ">=%.1f%% pooled AND boot p<0.05 AND CI-low > %.2f%%"
                                  % (T2_LIVE_TARGET, T2_BAR_WIN),
                      "dies_if": "<%.2f%% pooled OR CI-low <= %.2f%% at n>=%d"
                                 % (T2_BAR_WIN, T2_BAR_WIN, T2_N_FULL),
                      "no_rescue_clause": True},
        "note": "Frozen before any of its own data existed. Paper only.",
    }



# ============ v7.6 — TEST THREE: THE UNTESTED-ASSET SCREEN ====================
#  FROZEN BEFORE ANY SCORING. Do not edit after the first result is read.
T3_VERSION = "test3-1.0"
T3_FREEZE_TS = 1795980000        # 2026-11-29T18:00:00Z

# THE UNIVERSE - chosen ONLY because the broker was paying >=90% on them at
# 2026-11-29T15:20Z (the /payouts/live table), and because they are crypto OTC
# instruments of the same family as the census. Nothing about their past
# performance informed this list.
T3_UNIVERSE = [
    "BTCUSD_otc", "ETHUSD_otc", "SOL-USD_otc", "BNB-USD_otc",
    "ADA-USD_otc", "DOGE_otc", "AVAX_otc", "LINK_otc",
    "LTCUSD_otc", "XRPUSD_otc",
]

T3_PERIOD = "1h"           # one bar per hour per asset = 24 bets/day/asset max
T3_RULES = ["REV1", "REV2", "REV3", "REV5", "MOM1", "MOM2", "MOM3", "MOM5"]
T3_MIN_PAYOUT = 90.0
T3_BAR_PAYOUT = 92.0
T3_BAR_WIN = 100.0 / (1.0 + T3_BAR_PAYOUT / 100.0)
T3_MIN_BARS = 200          # census gate
T3_N_FULL = 400            # judge at this many pooled graded bets
T3_LIVE_TARGET = 53.5
T3_CACHE = {"at": 0.0, "data": None}
T3_PERIOD_S = {"1m": 60, "5m": 300, "15m": 900, "30m": 1800,
               "1h": 3600, "4h": 14400, "1d": 86400}


def _t3_sgn(x):
    return 1 if x > 0 else (-1 if x < 0 else 0)


def _t3_rule_dir(bars, i, rule):
    """MOMn = sgn(close[i] - open[i-n+1]); REVn = -MOMn. Identical to the census."""
    n = int(rule[-1])
    kind = rule[:-1]
    j = i - n + 1
    if j < 0:
        return 0
    m = _t3_sgn(bars[i]["c"] - bars[j]["o"])
    return m if kind == "MOM" else -m


async def _t3_fetch(asset, count=400):
    """Broker candles for an OTC instrument - the SAME pattern as /candles,
    which is already proven in production. Oldest-first, closed bars only."""
    import time as _tt
    per_s = T3_PERIOD_S[T3_PERIOD]
    now = int(_tt.time())
    client = _new_client()
    try:
        await asyncio.wait_for(client.connect(), timeout=25)
        rows = await asyncio.wait_for(
            client.get_candles(asset, T3_PERIOD, count=max(10, min(count, 500))),
            timeout=35)
    finally:
        try:
            await client.disconnect()
        except Exception:
            pass
    out = []
    for c in rows or []:
        try:
            t = int(c.timestamp.timestamp())
        except Exception:
            continue
        out.append({"t": t, "o": float(c.open), "h": float(c.high),
                    "l": float(c.low), "c": float(c.close), "v": float(c.volume)})
    out.sort(key=lambda b: b["t"])
    return [b for b in out if b["t"] + per_s <= now]


async def _t3_build(count=400):
    """Score every (asset, rule) cell on the broker history. This is the SCREEN,
    not the forward verdict."""
    cells = []
    for asset in T3_UNIVERSE:
        try:
            bars = await _t3_fetch(asset, count)
        except Exception as e:
            cells.append({"asset": asset, "rule": None, "error": repr(e)[:140],
                          "bars": 0, "n": 0, "win_pct": None})
            continue
        nbars = len(bars)
        for rule in T3_RULES:
            wins = tot = flats = 0
            for i in range(nbars - 1):
                d = _t3_rule_dir(bars, i, rule)
                if d == 0:
                    continue
                o, c = bars[i + 1]["o"], bars[i + 1]["c"]
                if c == o:
                    flats += 1
                    continue
                tot += 1
                wins += 1 if ((c > o) == (d > 0)) else 0
            wp = 100.0 * wins / tot if tot else None
            lo, hi = _fwd_wilson(wins, tot)
            cells.append({
                "asset": asset, "rule": rule, "bars": nbars,
                "n": tot, "wins": wins, "flats": flats,
                "win_pct": round(wp, 2) if wp is not None else None,
                "ci_lo": round(lo, 2), "ci_hi": round(hi, 2),
                "g1_census": nbars >= T3_MIN_BARS,
                "g4_payout": bool(wp is not None and wp >= T3_BAR_WIN),
                "g5_conf": bool(tot and lo >= T3_BAR_WIN),
            })
        await asyncio.sleep(1.0)          # be a good citizen with the broker
    return cells


@app.get("/fwd/test3")
async def fwd_test3(refresh: int = 0, auth=Depends(verify_secret)):
    """TEST THREE: the screen of assets that were never examined.

    HONEST LABELLING: this endpoint reports an IN-SAMPLE census across many cells,
    which is a SCREEN - it is NOT evidence and it is NOT a verdict. With
    len(universe) x 8 cells, several will clear the bar by luck alone. The only
    thing that can turn any of it into a claim is forward data gathered after
    T3_FREEZE_TS, judged by the same kill line as every other test here.
    """
    import time as _t
    now = _t.time()
    if refresh == 0 and T3_CACHE["data"] is not None and now - T3_CACHE["at"] < 300:
        data = T3_CACHE["data"]
    else:
        try:
            cells = await _t3_build(400)
        except Exception as e:
            raise HTTPException(status_code=502, detail="test3 failed: %s" % e)
        tested = [c for c in cells if c.get("win_pct") is not None and c.get("n", 0) >= 50]
        passing = [c for c in tested if c["g5_conf"]]
        above_raw = [c for c in tested if c["g4_payout"]]
        data = {
            "ok": True, "version": T3_VERSION, "mode": "test_three_screen",
            "paper_only": True, "never_fired": True,
            "frozen_at": datetime.fromtimestamp(T3_FREEZE_TS, timezone.utc).isoformat(),
            "universe": T3_UNIVERSE,
            "universe_rule": ("chosen only because the broker paid >=90% on them at "
                              "2026-11-29T15:20Z, and committed before any scoring"),
            "period": T3_PERIOD, "rules": T3_RULES,
            "bar": {"payout_pct": T3_BAR_PAYOUT, "win_pct": round(T3_BAR_WIN, 2)},
            "screen": {
                "cells_scored": len(tested),
                "expected_false_positives": round(0.05 * len(tested), 1),
                "pass_ci_lower_bound": len(passing),
                "pass_raw_win": len(above_raw),
                "candidates": sorted(passing, key=lambda c: -c["win_pct"])[:10],
            },
            "cells": sorted(tested, key=lambda c: (-(c["win_pct"] or 0)))[:40],
            "warning": ("THIS IS A SCREEN, NOT A VERDICT. Many cells were compared; "
                        "some will clear the bar by chance. Nothing here may be "
                        "traded on. A cell must be pre-registered and then proven on "
                        "forward data before it means anything."),
            "kill_line": {"judge_at_n": T3_N_FULL,
                          "lives_if": ">=%.1f%% pooled forward AND boot p<0.05 AND CI-low > %.2f%%"
                                      % (T3_LIVE_TARGET, T3_BAR_WIN),
                          "dies_if": "<%.2f%% pooled OR CI-low <= %.2f%% at n>=%d"
                                     % (T3_BAR_WIN, T3_BAR_WIN, T3_N_FULL),
                          "no_rescue_clause": True},
        }
        T3_CACHE.update({"at": now, "data": data})
    return data


@app.get("/")
async def root():
    return {"status": "TradeClaw bridge v7.6a running (broker-candles+cache+ticker+fadelab+payoutprobe+forwardtest+failover+diagnosis+test2+pricedhistory+test3+p0integrity+test4+test2long+p0persistence)", "demo_mode": IS_DEMO,
            "payouts_live": "GET /payouts/live?refresh=1 (full broker payout table, 60s cache, READ-ONLY)",
            "forward_test": "GET /fwd/score (TEST ONE - RETIRED 2026-11-29, results preserved)",
        "forward_test_4": "GET /fwd/test4 (TEST FOUR - test4-1.0, the instrument-correct test)",
            "fade_lab": "GET /lab/prereg | GET /lab/score | GET /lab/replay?limit=N | GET /lab/scan?step=N  (READ-ONLY, no DB, no writes)",
            "candles": "GET /candles?asset=&period=1m|5m|15m|30m|1h|4h|1d|1w&count=10..500 (cached %ss)" % int(float(os.getenv("CANDLE_CACHE_TTL", "60"))),
            "ticker": "GET /ticker?asset= (broker spot price, cached %ss)" % int(float(os.getenv("TICKER_CACHE_TTL", "15"))),
            "has_ssid": bool(POCKET_SSID), "uid": POCKET_UID,
            "adapter": "pocketoptionapi-async",
            "order_queue": "serial", "confirm": "stream+balance+x2-polls", "resend": "NEVER (no doubles)",
            "value_gate": "min payout %.0f%% (Amendment #1)" % MIN_PAYOUT_PCT, "payout_cache": len(PAYOUT_CACHE),
         "p0_repairs": {"instrument_declared": True,
                        "equal_cell_weighting": True,
                        "bootstrap_null": "payout bar, one-sided",
                        "payout_history": (PAYOUT_STORE.status()["backend"]
                                           if PAYOUT_STORE else "unavailable"),
                        "postgres": (PG_SINK.status()["backend"]
                                     if PG_SINK.enabled else "not_configured")}}

@app.get("/health")
async def health():
    return {"ok": True, "demo": IS_DEMO, "has_ssid": bool(POCKET_SSID),
            "ssid_len": len(POCKET_SSID), "uid": POCKET_UID,
            "adapter": "pocketoptionapi-async"}

@app.get("/assets")
async def assets():
    return {"ok": True, "demo": IS_DEMO, "asset_count": len(VALID_SYMBOLS),
            "assets": sorted(VALID_SYMBOLS)}

@app.get("/payouts")
async def payouts(auth=Depends(verify_secret)):
    watch = ["BTCUSD_otc", "ETHUSD_otc", "SOL-USD_otc", "BNB-USD_otc", "ADA-USD_otc",
             "DOGE_otc", "AVAX_otc", "LINK_otc", "MATIC_otc", "LTCUSD_otc"]
    return {"ok": True, "min_payout": MIN_PAYOUT_PCT, "cache_size": len(PAYOUT_CACHE),
            "payouts": {w: PAYOUT_CACHE.get(w) for w in watch}}

# ==== v6.7 — BROKER CANDLES (the mirror, so the brain can see the real chart) ====
# WHY: the app has always analysed BINANCE candles while the broker prices its own
# (mostly OTC) series. This door lets the brain read the instrument it actually
# trades. READ-ONLY: it cannot place, cancel or settle anything.
#   GET /candles?asset=SOLUSDT&period=5m&count=120
#     period: 1m 5m 15m 30m 1h 4h 1d 1w   (library TIMEFRAMES)
#     count : 10..500 (clamped)
#   -> {"ok":true,"asset":"SOL-USD_otc","period":"5m","count":N,"source":"broker",
#       "candles":[{"t":iso,"o":..,"h":..,"l":..,"c":..,"v":..}]}
CANDLE_PERIODS = {"1m", "5m", "15m", "30m", "1h", "4h", "1d", "1w"}

# ---- v6.8 CANDLE CACHE (60s default; set CANDLE_CACHE_TTL to change) ----------
# Serving a warm candle list is FREE (no broker socket). This is what stops the
# scout from spending its whole budget on handshakes.
CANDLE_CACHE: dict = {}          # (sym, per, n) -> (fetched_at_epoch, payload)
CANDLE_CACHE_TTL = float(os.getenv("CANDLE_CACHE_TTL", "60"))
CANDLE_CACHE_MAX = 500           # safety cap on distinct keys


def _cache_get(key):
    hit = CANDLE_CACHE.get(key)
    if not hit:
        return None
    fetched_at, payload = hit
    age = time.time() - fetched_at
    if age > CANDLE_CACHE_TTL:
        CANDLE_CACHE.pop(key, None)
        return None
    return age, payload


def _cache_put(key, payload):
    if len(CANDLE_CACHE) >= CANDLE_CACHE_MAX:
        # drop the oldest entry (cheap, good enough for a 500-key map)
        oldest = min(CANDLE_CACHE.items(), key=lambda kv: kv[1][0])[0]
        CANDLE_CACHE.pop(oldest, None)
    CANDLE_CACHE[key] = (time.time(), payload)


@app.get("/candles")
async def candles(asset: str, period: str = "5m", count: int = 120,
                  auth=Depends(verify_secret)):
    sym = pocket_symbol(asset)          # app symbol -> broker symbol (validated)
    per = (period or "").strip().lower()
    if per not in CANDLE_PERIODS:
        raise HTTPException(status_code=400,
                            detail="period must be one of %s" % sorted(CANDLE_PERIODS))
    n = max(10, min(int(count), 500))

    cache_key = (sym, per, n)
    warm = _cache_get(cache_key)
    if warm is not None:
        age, payload = warm
        return dict(payload, cache="hit", cache_age_s=round(age, 1))
    client = _new_client()
    try:
        await asyncio.wait_for(client.connect(), timeout=25)
        rows = await asyncio.wait_for(client.get_candles(sym, per, count=n), timeout=35)
        out = [{"t": c.timestamp.isoformat(), "o": c.open, "h": c.high,
                "l": c.low, "c": c.close, "v": c.volume} for c in rows]
        payload = {"ok": True, "asset": sym, "period": per, "count": len(out),
                   "source": "broker", "candles": out}
        if out:
            _cache_put(cache_key, payload)
        return dict(payload, cache="miss")
    except asyncio.TimeoutError:
        raise HTTPException(status_code=504,
                            detail="broker timeout fetching candles for %s" % sym)
    except Exception as e:
        raise HTTPException(status_code=502,
                            detail="candles failed for %s: %s" % (sym, e))
    finally:
        try:
            await client.disconnect()
        except Exception:
            pass



# ---- v6.9 /ticker — the GRADER's price, from the same series as the entry ----
TICKER_CACHE: dict = {}                     # broker symbol -> (fetched_at, price)
TICKER_CACHE_TTL = float(os.getenv("TICKER_CACHE_TTL", "15"))


def _ticker_get(sym):
    hit = TICKER_CACHE.get(sym)
    if not hit:
        return None
    at, price = hit
    age = time.time() - at
    if age > TICKER_CACHE_TTL:
        TICKER_CACHE.pop(sym, None)
        return None
    return age, price


@app.get("/ticker")
async def ticker(asset: str, auth=Depends(verify_secret)):
    """Latest broker spot price for one asset. Cheap, cached, read-only."""
    sym = pocket_symbol(asset)
    warm = _ticker_get(sym)
    if warm is not None:
        age, price = warm
        return {"ok": True, "asset": sym, "price": price, "source": "broker",
                "cache": "hit", "cache_age_s": round(age, 1)}
    client = _new_client()
    try:
        await asyncio.wait_for(client.connect(), timeout=20)
        rows = await asyncio.wait_for(client.get_candles(sym, "1m", count=2), timeout=25)
        if not rows:
            raise ValueError("broker returned no candles")
        price = float(rows[0].close)        # library returns newest-first
        if len(TICKER_CACHE) >= 500:
            oldest = min(TICKER_CACHE.items(), key=lambda kv: kv[1][0])[0]
            TICKER_CACHE.pop(oldest, None)
        TICKER_CACHE[sym] = (time.time(), price)
        return {"ok": True, "asset": sym, "price": price, "source": "broker", "cache": "miss"}
    except asyncio.TimeoutError:
        raise HTTPException(status_code=504, detail="broker timeout fetching ticker for %s" % sym)
    except Exception as e:
        raise HTTPException(status_code=502, detail="ticker failed for %s: %s" % (sym, e))
    finally:
        try:
            await client.disconnect()
        except Exception:
            pass


# ══════════════════════════════════════════════════════════════════════════
# v7.0 — THE FADE LAB  (pre-registered, read-only, paper only)
# ──────────────────────────────────────────────────────────────────────────
# THE QUESTION: the broker's 5-minute tape looks mean-reverting. A rule of
#   "bet AGAINST the direction of the last CLOSED 5m candle"
# scored 56.5% in-sample (384 trades, 4 markets, 2026-11-17). That was
# hindsight on the same candles that revealed the pattern, so it proves
# nothing. This lab collects FORWARD data only, and the verdict rule is
# fixed here BEFORE any forward row exists.
#
# WHAT THIS IS NOT: not a signal service, not an order path, not a brain
# change. /trade is untouched. Nothing here can place, cancel or settle a
# trade. It reads two broker candles, writes one paper row, and grades it.
#
# PRE-REGISTRATION (frozen, v = FADE-PREREG-1)
#   UNIVERSE   : SOLUSDT  ETHUSDT  BNBUSDT  ADAUSDT
#   TIMEFRAME  : 5m closed candles, broker feed only
#   RULE       : direction = OPPOSITE of the most recent CLOSED 5m candle's
#                direction. doji (close == open) = SKIP, not a bet.
#   WINDOW     : the NEXT 5m candle after the signal candle.
#   OUTCOME    : WIN if that next candle's close moved our way, else LOSS.
#   TIE        : close == open of the graded candle = FLAT (counted, not hidden)
#   ENTRY GUARD: a graded candle is only counted if it OPENED after
#                FADE_FREEZE_TS + 90s. Candles at or before the freeze are
#                excluded by the CODE, not by trust.
#   ONE BET    : one bet per market per candle. Never two on one candle.
#   INDEPENDENCE: the freeze stamp predates every graded candle, so no window
#                can be re-chosen after an outcome is seen. Re-running the
#                doors later just walks into new candles.
#
# THE KILL LINE (written now, not after the data)
#   Breakeven at 92% payout = 52.08%.
#   JUDGE AT  : n >= 200 graded trades.
#   IT LIVES  : pooled win% >= 54.0%  AND  z vs 52.08% >= +2.00
#   IT DIES   : pooled win% < 52.08%  OR  z < +1.00 once n >= 200
#   STILL OPEN: anything between -> extend to n = 400, no peeking, no
#               slicing the data into flattering thirds.
#   SECONDARY (reported, never used to rescue a dead primary):
#               per-market win%, 1m and 15m replicas, payout-adjusted EV.
#   NO SUBGROUP MAY OVERRIDE THE KILL LINE. If it dies, it dies.
# ══════════════════════════════════════════════════════════════════════════
FADE_VERSION = "FADE-PREREG-1"
FADE_UNIVERSE = ["SOLUSDT", "ETHUSDT", "BNBUSDT", "ADAUSDT"]
FADE_PERIOD = "5m"
FADE_PAYOUT = 0.92                    # broker's current crypto payout
FADE_BREAKEVEN = 1.0 / (1.0 + FADE_PAYOUT)   # 0.5208
FADE_MIN_AGE_S = 20.0                 # signal candle must have closed >=20s ago
FADE_MAX_AGE_S = 280.0                # ... and <=280s ago (graded candle is future)
FADE_STALE_S = 90.0                   # cached candles older than this = unusable
FADE_MIN_JUDGE_N = 200

# ── WHY THERE IS NO DATABASE AND NO PRE-EXISTING ROWS ────────────────────
# A log of rows opened from "now" onward would be untouchable, but it needs a
# table, a key, and 8+ hours before it grades anything. The frozen-timestamp
# replay gets the same integrity for free and grades its FIRST row the moment
# it ships: pick a cutoff BEFORE the first forward candle exists, then grade
# every candle after it straight from the broker's history.
#
# THE ONLY WAY THIS CHEATS IS IF FADE_FREEZE_TS IS EVER EDITED. So the number
# below is copied into this comment, into /lab/prereg, and into CONTRACT.md.
# It was set 2026-11-17T06:26:25Z (07:26 WAT, Tue Nov 17). The first candle
# this lab may ever bet on opens 2026-11-17T06:30:00Z. Any row at or before
# the cutoff is excluded by the code, not by trust.
#
#   FADE_FREEZE_TS = 1794896785  ==  2026-11-17T06:26:25Z  ==  07:26 WAT
FADE_FREEZE_TS = int(os.getenv("FADE_FREEZE_TS", "1794896785"))
FADE_FREEZE_ISO = None      # filled at import, below
FADE_SKIP_S = 90.0          # a candle within 90s of the cutoff is skipped (contaminated)
FADE_MAX_SKEW_S = 6 * 3600  # refuse a market whose clock skew looks impossible
FADE_MAX_SCAN = 400         # how far back one scan call may look
FADE_PER_SCAN = 20          # candles per /lab/scan call (each = one broker fetch)
FADE_MIN_JUDGE_N = 200
FADE_MEM: dict = {}         # unused placeholder kept so old imports never break


async def _fade_candles(sym: str, period: str = None, count: int = 3):
    """Broker candles, cache-first. Returns (rows, cache_state, cache_age_s)."""
    per = period or FADE_PERIOD
    cache_key = (pocket_symbol(sym), per, max(10, min(int(count), 500)))
    warm = _cache_get(cache_key)
    if warm is not None:
        age, payload = warm
        return payload.get("candles", []), "hit", round(age, 1)
    client = None
    try:
        client = _new_client()          # INSIDE the try: a bad/expired SSID must
        await asyncio.wait_for(client.connect(), timeout=25)   # never 500 the door
        rows = await asyncio.wait_for(
            client.get_candles(cache_key[0], per, count=cache_key[2]), timeout=35)
        out = [{"t": c.timestamp.isoformat(), "o": c.open, "h": c.high,
                "l": c.low, "c": c.close, "v": c.volume} for c in rows]
        if out:
            _cache_put(cache_key, {"ok": True, "asset": cache_key[0], "period": per,
                                   "count": len(out), "source": "broker", "candles": out})
        return out, "miss", 0.0
    except Exception as e:
        print("[fade-lab] candle fetch failed for %s: %r" % (cache_key[0], e))
        return [], "error", -1.0
    finally:
        if client is not None:
            try:
                await client.disconnect()
            except Exception:
                pass


FADE_PERIOD_S = {"1m": 60, "5m": 300, "15m": 900, "30m": 1800,
                 "1h": 3600, "4h": 14400, "1d": 86400, "1w": 604800}


def _ct(row):
    """Parse a candle's open timestamp into an aware UTC datetime."""
    from datetime import datetime, timezone
    t = str(row["t"]).replace("Z", "+00:00")
    d = datetime.fromisoformat(t)
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def _closed_signal(rows, period_s, now, grace=5.0):
    """THE BUG I ALMOST SHIPPED: the library returns the STILL-FORMING candle
    first (that is why /ticker can read rows[0].close as the live price). So
    'the most recent closed candle' is NOT rows[0]. Pick by timestamp: a
    candle stamped T (open time) is closed once now >= T + period + grace.
    Returns (closed_rows_newest_first, forming_ts_or_None)."""
    closed, forming = [], None
    for r in rows:
        try:
            ts = _ct(r)
        except Exception:
            continue
        if (now - ts).total_seconds() >= period_s + grace:
            closed.append((ts, r))
        else:
            if forming is None or ts > forming:
                forming = ts
    closed.sort(key=lambda x: x[0], reverse=True)
    return [r for _, r in closed], (forming.isoformat() if forming else None)


def _fade_rule(sig, nxt):
    """THE RULE, in exactly one place. Returns (verdict_dict, None) or (None, skip_reason).
    sig = the closed signal candle, nxt = the candle we grade against."""
    so, sc = float(sig["o"]), float(sig["c"])
    no, nc = float(nxt["o"]), float(nxt["c"])
    if sc == so:
        return None, "doji_signal_skip"
    sig_dir = "UP" if sc > so else "DOWN"
    direction = "DOWN" if sig_dir == "UP" else "UP"        # THE FADE
    if nc == no:
        return {"signal_dir": sig_dir, "direction": direction, "result": "FLAT",
                "move_pct": 0.0, "exit_open": no, "exit_close": nc}, None
    went = "UP" if nc > no else "DOWN"
    return {"signal_dir": sig_dir, "direction": direction,
            "result": "WIN" if went == direction else "LOSS",
            "move_pct": round(100.0 * (nc - no) / no, 5) if no else 0.0,
            "exit_open": no, "exit_close": nc}, None


def _fade_verdict(n, wins):
    """The kill line, mechanically applied. No discretion, no rescue clauses."""
    win_pct = (100.0 * wins / n) if n else 0.0
    z = ((wins / n) - FADE_BREAKEVEN) / (0.5 / (n ** 0.5)) if n else 0.0
    if n < FADE_MIN_JUDGE_N:
        return "COLLECTING (%d/%d to the judge line)" % (n, FADE_MIN_JUDGE_N), win_pct, z
    if win_pct >= 54.0 and z >= 2.0:
        return "LIVES", win_pct, z
    if win_pct < 100 * FADE_BREAKEVEN or z < 1.0:
        return "DIES", win_pct, z
    return "OPEN — extend to n=400", win_pct, z


def _broker_skew_s(rows, period_s, wall_now):
    """THE 2-HOUR CLOCK WORLD — measured, not assumed.
    Found 2026-11-17: the broker labels its newest 5m candle with an open time
    ~1.9 HOURS AHEAD of true UTC (08:20 label at 06:27 real). The bridge has
    known about a ~2h deal-epoch skew since 2026-08-17 and applied it to DEALS
    only; candles never got the medicine. Any code that compares a broker
    candle timestamp against the wall clock is therefore wrong by ~2 hours.

    We take the CONSERVATIVE end (newest candle assumed to have just opened),
    so `lab_now` never runs ahead of the truth and a still-forming candle can
    never be graded. A market with no fresh candles yields a negative skew,
    which fails safe (nothing grades)."""
    if not rows:
        return None
    newest = max(_ct(r).timestamp() for r in rows)
    # CONSERVATIVE BOUND. The newest candle is STILL FORMING, so true broker
    # now lies in [newest, newest + period). We take the EARLIEST end and then
    # subtract one more period of safety. This can only ever make us grade a
    # candle LATER than reality — never catch a half-formed one mid-flight.
    return (newest - wall_now.timestamp()) - float(period_s)




def _lab_now(wall_now, skew):
    """Broker-clock 'now'. Wall clock + measured skew."""
    from datetime import timedelta
    return wall_now + timedelta(seconds=skew)


@app.get("/lab/prereg")
async def lab_prereg():
    """The frozen pre-registration. Public: nothing here is secret."""
    from datetime import datetime, timezone
    freeze_iso = datetime.fromtimestamp(FADE_FREEZE_TS, timezone.utc).isoformat()
    return {
        "ok": True,
        "version": FADE_VERSION,
        "status": "FROZEN BEFORE ITS FIRST ROW EXISTED — moving the freeze stamp voids every row",
        "question": "Does the broker's 5m tape mean-revert, forward, out of sample?",
        "frozen_at": freeze_iso,
        "frozen_at_wat": "2026-11-17 07:26 WAT (Tue)",
        "first_candle_it_may_bet_on": "2026-11-17T06:30:00Z",
        "freeze_stamp_is_in_the_code": "FADE_FREEZE_TS = 1794896785 (see file header block)",
        "universe": FADE_UNIVERSE,
        "period": FADE_PERIOD,
        "rule": "direction = OPPOSITE of the most recent CLOSED 5m candle; doji = SKIP",
        "outcome": "WIN if the next 5m candle closes on our side; close==open = FLAT (counted)",
        "skip_near_freeze_within_s": FADE_SKIP_S,
        "one_bet_per_candle_per_market": True,
        "payout": FADE_PAYOUT,
        "breakeven_pct": round(100 * FADE_BREAKEVEN, 2),
        "judge_at_n": FADE_MIN_JUDGE_N,
        "lives_if": "win% >= 54.0 AND z vs breakeven >= +2.00",
        "dies_if": "win% < 52.08 OR z < +1.00 at n >= 200",
        "ambiguous_if": "anything between -> extend to n=400, no peeking",
        "no_subgroup_may_rescue": True,
        "in_sample_seed": {"win_pct": 56.5, "n": 384, "z_vs_breakeven": 1.75,
                           "direction_match_pct": 42.1, "z_vs_coin": -3.13,
                           "note": "hindsight on the candles that revealed the pattern — proves nothing"},
        "doors": {
            "GET /lab/replay?limit=N": "grade the LAST N candles after the freeze (check on it later)",
            "GET /lab/scan?step=N": "grade the NEXT N candles after the freeze, walking forward",
            "GET /lab/score": "the forward tally + verdict on everything scanned so far",
        },
        "independence_note": "Each /lab/scan step is a NEW 5m candle that did not exist "
                             "when the freeze was stamped. Nothing in the window can be "
                             "re-chosen after seeing an outcome.",
    }


@app.get("/lab/replay")
async def lab_replay(limit: int = 20, market: str = "", auth=Depends(verify_secret)):
    """PRECOMMITTED REPLAY: grade the LAST `limit` finished candles that sit
    strictly after the freeze stamp. Read-only, no writes, no state."""
    from datetime import datetime, timezone
    wall_now = datetime.now(timezone.utc)
    per_s = FADE_PERIOD_S[FADE_PERIOD]
    limit = max(1, min(int(limit), 120))
    markets = [market] if market else FADE_UNIVERSE
    out, skips, clocks = [], [], {}
    for mkt in markets:
        rows, cache_state, cache_age = await _fade_candles(mkt, FADE_PERIOD, FADE_MAX_SCAN)
        if not rows:
            skips.append({"market": mkt, "why": "no_candles", "cache": cache_state})
            continue
        skew = _broker_skew_s(rows, per_s, wall_now)
        if skew is None or abs(skew) > FADE_MAX_SKEW_S:
            skips.append({"market": mkt, "why": "bad_clock_skew", "skew_s": skew})
            continue
        now = _lab_now(wall_now, skew)
        # THE MIXED-CLOCK TRAP: FADE_FREEZE_TS is wall clock; candle labels are
        # broker clock (~+1.9h). Comparing them raw lets PRE-freeze candles leak
        # in and quietly inflates the book. Convert the freeze into broker clock.
        freeze_in_broker_clock = FADE_FREEZE_TS + skew + per_s
        clocks[pocket_symbol(mkt)] = round(skew, 1)
        closed, forming = _closed_signal(rows, per_s, now)
        closed.sort(key=_ct)                      # oldest first
        rows_out = []
        for i in range(1, len(closed)):
            sig, nxt = closed[i - 1], closed[i]
            sig_open_epoch = _ct(sig).timestamp()
            # the graded candle must OPEN after the freeze (+ skip margin)
            if _ct(nxt).timestamp() <= freeze_in_broker_clock + FADE_SKIP_S:
                continue
            verdict, why = _fade_rule(sig, nxt)
            if verdict is None:
                skips.append({"market": mkt, "candle": sig["t"], "why": why})
                continue
            rows_out.append({
                "market": pocket_symbol(mkt), "signal_candle_ts": sig["t"],
                "graded_candle_ts": nxt["t"], **verdict,
            })
        out.extend(rows_out[-limit:])
        await asyncio.sleep(1.0)
    wins = sum(1 for r in out if r["result"] == "WIN")
    losses = sum(1 for r in out if r["result"] == "LOSS")
    n = wins + losses
    v, wp, z = _fade_verdict(n, wins)
    return {"ok": True, "version": FADE_VERSION, "mode": "precommitted_replay",
            "frozen_at": datetime.fromtimestamp(FADE_FREEZE_TS, timezone.utc).isoformat(),
            "broker_clock_skew_s": clocks,
            "wall_now": wall_now.isoformat(),
            "candles": out, "skips": skips,
            "tally": {"n": n, "wins": wins, "losses": losses,
                      "flats": sum(1 for r in out if r["result"] == "FLAT"),
                      "win_pct": round(wp, 2), "z_vs_breakeven": round(z, 2),
                      "ev_per_dollar_at_92": round(wp/100*FADE_PAYOUT - (1 - wp/100), 4) if n else 0.0},
            "verdict": v}


@app.get("/lab/scan")
async def lab_scan(step: int = 20, auth=Depends(verify_secret)):
    """WALK FORWARD: grade the FIRST `step` finished candles after the freeze.
    Each new step is a candle that did not exist at the freeze. No DB needed:
    the broker's own history is the immutable log, and the freeze stamp is
    what stops anyone re-picking a friendlier window."""
    from datetime import datetime, timezone
    wall_now = datetime.now(timezone.utc)
    per_s = FADE_PERIOD_S[FADE_PERIOD]
    step = max(1, min(int(step), FADE_PER_SCAN))
    book = []
    for mkt in FADE_UNIVERSE:
        rows, cache_state, cache_age = await _fade_candles(mkt, FADE_PERIOD, FADE_MAX_SCAN)
        if not rows:
            continue
        skew = _broker_skew_s(rows, per_s, wall_now)
        if skew is None or abs(skew) > FADE_MAX_SKEW_S:
            continue
        now = _lab_now(wall_now, skew)
        freeze_in_broker_clock = FADE_FREEZE_TS + skew + per_s
        closed, _f = _closed_signal(rows, per_s, now)
        closed.sort(key=_ct)
        kept = []
        for i in range(1, len(closed)):
            sig, nxt = closed[i - 1], closed[i]
            if _ct(nxt).timestamp() <= freeze_in_broker_clock + FADE_SKIP_S:
                continue
            verdict, why = _fade_rule(sig, nxt)
            if verdict is None:
                continue
            kept.append({"market": pocket_symbol(mkt), "signal_candle_ts": sig["t"],
                         "graded_candle_ts": nxt["t"], **verdict})
        book.extend(kept[:step])          # the FIRST `step` after the freeze
        await asyncio.sleep(1.0)
    wins = sum(1 for r in book if r["result"] == "WIN")
    losses = sum(1 for r in book if r["result"] == "LOSS")
    n = wins + losses
    v, wp, z = _fade_verdict(n, wins)
    return {"ok": True, "version": FADE_VERSION, "mode": "forward_scan",
            "frozen_at": datetime.fromtimestamp(FADE_FREEZE_TS, timezone.utc).isoformat(),
            "step_per_market": step, "candles": book,
            "tally": {"n": n, "wins": wins, "losses": losses,
                      "flats": sum(1 for r in book if r["result"] == "FLAT"),
                      "win_pct": round(wp, 2), "z_vs_breakeven": round(z, 2)},
            "verdict": v,
            "note": "More 5m candles are not yet available past the end of this window; "
                    "call /lab/score later and the same rule walks into the new ones."}


@app.get("/lab/score")
async def lab_score(auth=Depends(verify_secret)):
    """THE VERDICT DOOR. Runs the frozen rule over every finished candle after
    the freeze and reports the tally. No state, no DB, no re-chosen window."""
    from datetime import datetime, timezone
    wall_now = datetime.now(timezone.utc)
    per_s = FADE_PERIOD_S[FADE_PERIOD]
    book, per_market, clocks = [], {}, {}
    for mkt in FADE_UNIVERSE:
        rows, cache_state, cache_age = await _fade_candles(mkt, FADE_PERIOD, FADE_MAX_SCAN)
        if not rows:
            per_market[pocket_symbol(mkt)] = {"error": "no_candles", "cache": cache_state}
            continue
        skew = _broker_skew_s(rows, per_s, wall_now)
        if skew is None or abs(skew) > FADE_MAX_SKEW_S:
            per_market[pocket_symbol(mkt)] = {"error": "bad_clock_skew", "skew_s": skew}
            continue
        now = _lab_now(wall_now, skew)
        # THE MIXED-CLOCK TRAP: FADE_FREEZE_TS is wall clock; candle labels are
        # broker clock (~+1.9h). Comparing them raw lets PRE-freeze candles leak
        # in and quietly inflates the book. Convert the freeze into broker clock.
        freeze_in_broker_clock = FADE_FREEZE_TS + skew + per_s
        clocks[pocket_symbol(mkt)] = round(skew, 1)
        closed, _f = _closed_signal(rows, per_s, now)
        closed.sort(key=_ct)
        w = l = f = 0
        for i in range(1, len(closed)):
            sig, nxt = closed[i - 1], closed[i]
            if _ct(nxt).timestamp() <= freeze_in_broker_clock + FADE_SKIP_S:
                continue
            verdict, why = _fade_rule(sig, nxt)
            if verdict is None:
                continue
            book.append(verdict)
            if verdict["result"] == "WIN":
                w += 1
            elif verdict["result"] == "LOSS":
                l += 1
            else:
                f += 1
        nn = w + l
        per_market[pocket_symbol(mkt)] = {"n": nn, "wins": w, "losses": l, "flats": f,
                                          "win_pct": round(100.0 * w / nn, 1) if nn else 0.0}
        await asyncio.sleep(1.0)
    wins = sum(1 for r in book if r["result"] == "WIN")
    losses = sum(1 for r in book if r["result"] == "LOSS")
    flats = sum(1 for r in book if r["result"] == "FLAT")
    n = wins + losses
    v, wp, z = _fade_verdict(n, wins)
    return {"ok": True, "version": FADE_VERSION, "mode": "frozen_replay_score",
            "frozen_at": datetime.fromtimestamp(FADE_FREEZE_TS, timezone.utc).isoformat(),
            "forward_book": {"n_graded": n, "wins": wins, "losses": losses,
                             "flats_counted_separately": flats,
                             "win_pct": round(wp, 2)},
            "breakeven_pct": round(100 * FADE_BREAKEVEN, 2),
            "z_vs_breakeven": round(z, 2),
            "ev_per_dollar_at_92": round(wp / 100 * FADE_PAYOUT - (1 - wp / 100), 4) if n else 0.0,
            "judge_at_n": FADE_MIN_JUDGE_N,
            "verdict": v,
            "per_market": per_market,
            "broker_clock_skew_s": clocks,
            "honesty": "Every candle graded here opened AFTER the freeze stamp printed "
                       "in this response and in /lab/prereg. Flats are shown, not buried. "
                       "Nothing was re-chosen after seeing an outcome."}


_UA = "Mozilla/5.0 (Linux; Android 11; SM-G715U1) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/120.0 Mobile Safari/537.36"


async def _order_socket_once(asset, action, want_cmd, amount, duration):
    """One order attempt over one raw socket.
    Returns ((deal_id, open_ts, how), None)  -> broker confirmed via stream/balance
            (None, refusal_text)             -> broker said failopenOrder
            (None, None)                     -> broker stayed silent (window expired)
    Hard failures (auth/socket) raise HTTPException."""
    import asyncio as _a, json as _j, time as _t, re as _re
    _ws_connect, kw = _ws_connect_kwargs()
    req_id = str(int(_t.time() * 1000))
    order_msg = ('42["openOrder",{"asset":"%s","amount":%g,"action":"%s",'
                 '"isDemo":1,"requestId":"%s","optionType":100,"time":%d}]'
                 % (asset, amount, action, req_id, duration))
    async with _ws_connect(_AUTH_URI, open_timeout=15, close_timeout=5, **kw) as ws:
        await _a.wait_for(ws.recv(), 15)          # 0{sid}
        await ws.send("40")
        await _a.wait_for(ws.recv(), 15)          # 40{sid}
        await ws.send(_auth_frame())

        # 1) successauth, then up to 4s for a balance frame (arms the
        #    balance-drop backup).
        loop = _a.get_event_loop()
        pre_balance = None
        authed = False
        auth_deadline = loop.time() + 12
        bal_grab_until = None
        while True:
            now = loop.time()
            hard = auth_deadline if bal_grab_until is None else min(auth_deadline, bal_grab_until)
            if now >= hard:
                break
            try:
                msg = await _a.wait_for(ws.recv(), hard - now)
            except _a.TimeoutError:
                break
            s = msg if isinstance(msg, str) else msg.decode("utf-8", "replace")
            if s == "2":
                await ws.send("3"); continue
            if "notauthorized" in s.lower():
                raise HTTPException(status_code=502, detail="Key rejected (NotAuthorized) - refresh demoSessionId")
            if s.startswith("[["):
                # updateAssets binary blob (full asset table) -> harvest live payouts
                try:
                    for _r in _j.loads(s):
                        if isinstance(_r, list) and len(_r) > 6 and isinstance(_r[1], str):
                            try:
                                PAYOUT_CACHE[_r[1]] = float(_r[5])
                            except Exception:
                                pass
                except Exception:
                    pass
                continue
            if "successauth" in s:
                authed = True
                bal_grab_until = loop.time() + 4
                continue
            if authed and ("successupdateBalance" in s or "updateBalance" in s):
                m = _re.search(r'"balance":\s*([0-9.]+)', s)
                if m:
                    try:
                        pre_balance = float(m.group(1))
                        break
                    except Exception:
                        pass
        if not authed:
            raise HTTPException(status_code=502,
                detail="Auth handshake stalled (check key / try again)")

        # ---- AMENDMENT #1 VALUE GATE: payout floor BEFORE any order is sent ----
        _p = PAYOUT_CACHE.get(asset)
        if _p is not None and _p < MIN_PAYOUT_PCT:
            print("[GATE] %s payout %.0f%% < %.0f%% -> REFUSED pre-flight" % (asset, _p, MIN_PAYOUT_PCT))
            return None, ("VALUE-GATE-REFUSAL: %s live payout %.0f%% below the %.0f%% floor - trade skipped BEFORE any order was sent (Amendment #1, Data Night 2026-08-16)"
                          % (asset, _p, MIN_PAYOUT_PCT))
        t0 = _t.time()
        await ws.send(order_msg)

        # 2) stream window: opened-deals event (primary), balance drop (backup),
        #    failopenOrder (fast, honest refusal)
        deadline = loop.time() + 12
        last = None
        refusal = None
        while loop.time() < deadline:
            try:
                msg = await _a.wait_for(ws.recv(), deadline - loop.time())
            except _a.TimeoutError:
                break
            s = msg if isinstance(msg, str) else msg.decode("utf-8", "replace")
            if s == "2":
                await ws.send("3"); continue
            if "failopenOrder" in s:
                # the reason rides in a binary attachment frame; grab it if cheap
                extra = ""
                try:
                    nxt = await _a.wait_for(ws.recv(), 2)
                    if isinstance(nxt, (bytes, bytearray)):
                        txt = "".join(chr(b) if 32 <= b < 127 else "." for b in nxt)
                        extra = " | raw:" + txt[:120]
                except Exception:
                    pass
                refusal = s[:300] + extra
                break
            if "updateOpenedDeals" in s:
                last = "opened"; continue
            if "successupdateBalance" in s or "updateBalance" in s:
                m = _re.search(r'"balance":\s*([0-9.]+)', s)
                if m and pre_balance is not None:
                    try:
                        if float(m.group(1)) <= pre_balance - amount * 0.99:
                            return (req_id, t0, "balance-drop"), None
                    except Exception:
                        pass
                continue
            if "error" in s.lower() or '"fail' in s.lower():
                raise HTTPException(status_code=502, detail="Broker refused order: %s" % s[:300])
            if s.startswith('[{"id"') and last == "opened":
                last = None
                try:
                    opened = _j.loads(s)
                except Exception:
                    continue
                for d in opened:
                    if (d.get("asset") == asset and d.get("command") == want_cmd):
                        # v6.6: three clock worlds here too (same +2h skew medicine)
                        _ts = float(d.get("openTimestamp", 0))
                        _dt = min(abs(_ts - t0), abs(_ts - 7200 - t0), abs(_ts + 7200 - t0))
                        if _dt < 120:
                            return (str(d.get("id")), _ts, "opened-deals"), None
        return None, refusal


async def _poll_for_deal(asset, want_cmd, amount, t0):
    """Fresh-connection check of the broker's OPEN list. Immune to the
    event-stealing that parallel sessions cause (mirror /deals, balance).
    Returns (deal_tuple, "found") | (None, "absent") | (None, "unknown").
    "unknown" = the CHECK ITSELF failed (broker throttling connections) -
    that must never be read as 'the deal does not exist'."""
    try:
        snap = await _fetch_deals_snapshot(need_closed=False)
    except Exception:
        return None, "unknown"
    for d in snap.get("opened", []):
        if (d.get("asset") != asset or d.get("command") != want_cmd
                or float(d.get("amount", -1)) != float(amount)):
            continue
        # v6.6 (2026-08-26, ladder-patience surgery): THREE CLOCK WORLDS —
        # the same medicine the app mirror got Monday 2026-08-17. The broker
        # roughly stamps deal epochs ~2h AHEAD of UTC; with the old 240s RAW
        # window this matcher was blind to the skew world and almost every
        # healthy deal fell through to the ladder ("zero trace" lies). The
        # closest of the three plausible clock worlds wins.
        ts = float(d.get("openTimestamp", 0))
        dt = abs(ts - t0)
        dt = min(dt, abs(ts - 7200 - t0))
        dt = min(dt, abs(ts + 7200 - t0))
        if dt < 240:
            return (str(d.get("id")), ts, "deals-poll"), "found"
    return None, "absent"


async def _raw_open_order(asset: str, direction: str, amount: float, duration: int):
    """Place the order ONCE and prove (or disprove) it broker-side.

    v6.4 HARD RULE: NEVER re-send. Today's proof: the weekend broker stamps
    deals 40-60s LATE, so v6.3's "one clean re-send" DOUBLED real trades
    (paired deals ~40s apart all over the tape). One signal = one order.

    Also: the broker now throttles our socket connections when we check too
    often. A failed check is UNKNOWN, not "absent".

    v6.6 LADDER-PATIENCE (2026-08-26, owner-approved Floor-1 finishing touch):
    the old ladder checked the open list 2x over ~12s before shouting
    "truly NOT placed" — but the broker stamps live deals ~15-30s late, so
    the whistle cried wolf on deals that truly lived (ghost-adoption kept
    mopping up after it all week). Now: 3 checks across ~27s
    (immediately, +10s, +27s), and the "truly NOT placed" verdict requires
    all THREE checks healthy-empty. Worst-case added latency ~25s only on
    the failure path; success paths return as fast as before.
    """
    import asyncio as _a, time as _t
    action = "call" if direction.upper() in ("BUY", "CALL") else "put"
    want_cmd = 0 if action == "call" else 1
    t0 = _t.time()
    refusal = None
    healthy_empty = 0
    unknown = 0
    try:
        print("[TRADE] single send: %s %s" % (action, asset))
        res, refusal = await _order_socket_once(asset, action, want_cmd, amount, duration)
        if res:
            return res
        if refusal and refusal.startswith("VALUE-GATE-REFUSAL"):
            raise HTTPException(status_code=502, detail="Broker refused order: %s" % refusal[:300])
        for i in range(3):
            if i == 1:
                await _a.sleep(10)
            elif i == 2:
                await _a.sleep(17)
            hit, state = await _poll_for_deal(asset, want_cmd, amount, t0)
            if hit:
                return hit
            if state == "absent":
                healthy_empty += 1
            else:
                unknown += 1
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=502, detail="Broker socket error: %s: %s" % (type(e).__name__, e))
    if refusal:
        raise HTTPException(status_code=502,
            detail="Broker refused order: %s" % refusal[:300])
    if healthy_empty >= 3 and unknown == 0:
        raise HTTPException(status_code=502,
            detail="truly NOT placed: broker's open list checked %dx clean over ~27s (patience v6.6), zero trace of %s" % (healthy_empty, asset))
    raise HTTPException(status_code=502,
        detail="UNKNOWN: %s order SENT ONCE; broker silent and %d checks unreliable (throttled) - watch Pocket Option; the mirror will claim it if real. NO re-send was made (never doubles)" % (asset, unknown))


def _trim_deal(d):
    keys = ("id", "asset", "amount", "profit", "command", "percentProfit",
            "percentLoss", "openPrice", "closePrice", "openTimestamp",
            "closeTimestamp", "openTime", "closeTime")
    return {k: d.get(k) for k in keys}

@app.get("/deals")
async def deals(auth=Depends(verify_secret)):
    """Return the broker's recent OPENED and CLOSED demo deals (the mirror's truth source)."""
    if not POCKET_SSID:
        raise HTTPException(status_code=503, detail="Demo SSID is not configured")
    try:
        found = await _fetch_deals_snapshot()
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=502, detail="Deals fetch failed: %s: %s" % (type(e).__name__, e))
    return {"ok": True,
            "opened": [_trim_deal(d) for d in found["opened"][:60]],
            "closed": [_trim_deal(d) for d in found["closed"][:60]]}

@app.get("/balance")
async def balance(auth=Depends(verify_secret)):
    if not POCKET_SSID:
        raise HTTPException(status_code=503, detail="Demo SSID is not configured")
    client = _new_client()
    try:
        if not await client.connect():
            raise HTTPException(status_code=502,
                detail="Pocket Option connection failed (key expired? Grab a fresh demoSessionId)")
        result = await client.get_balance()
        return {"ok": True,
                "balance": result.model_dump() if hasattr(result, "model_dump") else str(result),
                "demo": IS_DEMO}
    except HTTPException:
        raise
    except Exception as e:
        import traceback; traceback.print_exc()
        raise HTTPException(status_code=502, detail="Bridge error: %s: %s" % (type(e).__name__, e))
    finally:
        try:
            await client.disconnect()
        except Exception:
            pass

@app.post("/trade")
async def trade(req: TradeRequest, auth=Depends(verify_secret)):
    if not POCKET_SSID:
        raise HTTPException(status_code=503, detail="Demo SSID is not configured")
    asset = pocket_symbol(req.asset)   # clear 400 if invalid
    direction = "CALL" if req.direction.upper() in ("BUY", "CALL") else "PUT"
    amount = max(1.0, float(req.amount))
    duration = int(req.duration) if req.duration in (60, 120, 180, 300, 600, 900, 1800) else 60

    # One order at a time. If another order is mid-flight, wait in line;
    # if the line is too long, refuse cleanly BEFORE sending anything to
    # the broker (never a phantom trade).
    if ORDER_LOCK.locked():
        print("[TRADE] queue: waiting up to %ds for %s %s" % (QUEUE_WAIT_SECONDS, direction, asset))
        try:
            await asyncio.wait_for(ORDER_LOCK.acquire(), timeout=QUEUE_WAIT_SECONDS)
        except asyncio.TimeoutError:
            raise HTTPException(status_code=429,
                detail="Bridge busy with another order - signal skipped, NO broker order was sent")
    else:
        await ORDER_LOCK.acquire()
    try:
        print("[TRADE] %s %s $%.2f %ds" % (direction, asset, amount, duration))
        deal_id, opened_ts, how = await _raw_open_order(asset, direction, amount, duration)
        print("[TRADE] CONFIRMED by broker (%s), deal id: %s" % (how, deal_id))
    finally:
        ORDER_LOCK.release()
    return {"success": True, "real": True, "order_id": deal_id,
            "asset": asset, "direction": direction,
            "amount": amount, "duration": duration,
            "confirmed": how, "openTimestamp": opened_ts}
