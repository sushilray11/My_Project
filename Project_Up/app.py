import streamlit as st
import pandas as pd
import json as _json
import os as _os
import datetime as _dt

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Project Up — Short-Term Stock Screener",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [data-testid="stAppViewContainer"], .main {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
}
.main { background: #f1f5f9 !important; }
.main .block-container {
    padding-top: 0 !important; padding-left: 0 !important;
    padding-right: 0 !important; padding-bottom: 0 !important;
    max-width: 100% !important;
}
[data-testid="stHeader"]    { display: none !important; height: 0 !important; }
[data-testid="stToolbar"]   { display: none !important; }
[data-testid="stDecoration"]{ display: none !important; }
header { display: none !important; height: 0 !important; }
:root  { --header-height: 0rem !important; }
section.main > div { padding-top: 0 !important; margin-top: 0 !important; }
.appview-container .main .block-container { padding-top: 0 !important; }
[data-testid="stMainBlockContainer"] { padding-top: 0 !important; }
div.block-container { padding-top: 0 !important; margin-top: 0 !important; }
.stApp > div:first-child { padding-top: 0 !important; margin-top: 0 !important; }
.top-navbar { margin-top: -2rem !important; }
[data-testid="stVerticalBlock"] > [data-testid="stVerticalBlockBorderWrapper"],
[data-testid="stVerticalBlock"] > div { gap: 0 !important; }

[data-testid="stSidebar"] {
    background: #0f172a !important;
    border-right: 1px solid #1e293b !important;
}
[data-testid="stSidebar"] p, [data-testid="stSidebar"] label,
[data-testid="stSidebar"] span, [data-testid="stSidebar"] small,
[data-testid="stSidebar"] .stCaption { color: #94a3b8 !important; }
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 { color: #f1f5f9 !important; }

.top-navbar {
    background: linear-gradient(135deg, #052e16 0%, #064e3b 100%);
    padding: 1.1rem 2.2rem;
    display: flex; align-items: center; justify-content: space-between;
    margin-bottom: 0;
}
.nav-title   { font-size: 1.45rem; font-weight: 700; color: #f8fafc; letter-spacing: -0.02em; margin: 0; }
.nav-subtitle{ font-size: 0.78rem; color: #94a3b8; margin-top: 3px; }
.nav-badge   {
    background: #10b981; color: #ecfdf5;
    padding: 5px 14px; border-radius: 20px;
    font-size: 0.75rem; font-weight: 600; letter-spacing: 0.03em;
}
.content-wrap { padding: 0.6rem 2rem; }

div[data-testid="metric-container"] {
    background: white; border-radius: 8px;
    padding: 0.4rem 0.8rem !important;
    box-shadow: 0 1px 3px rgba(0,0,0,0.08);
    border-left: 3px solid #10b981;
}
div[data-testid="metric-container"] label,
div[data-testid="metric-container"] [data-testid="stMetricLabel"] p {
    color: #64748b !important; font-size: 0.68rem !important;
    text-transform: uppercase; letter-spacing: 0.05em; font-weight: 500 !important;
}
div[data-testid="metric-container"] [data-testid="stMetricValue"],
div[data-testid="metric-container"] [data-testid="stMetricValue"] > div {
    color: #0f172a !important; font-size: 0.9rem !important; font-weight: 700 !important; line-height: 1.3 !important;
}

.section-header {
    background: linear-gradient(135deg, #052e16 0%, #064e3b 100%); padding: 0.85rem 1.4rem;
    border-radius: 10px 10px 0 0;
    display: flex; align-items: center; justify-content: space-between;
    margin-top: 0.5rem;
}
.section-header-title { color: #f8fafc; font-size: 0.95rem; font-weight: 600; }
.section-badge {
    background: #10b981; color: #ecfdf5;
    padding: 3px 10px; border-radius: 12px; font-size: 0.72rem; font-weight: 600;
}
.section-body {
    background: white; padding: 1rem 1.2rem;
    border-radius: 0 0 10px 10px;
    border: 1px solid #e2e8f0; border-top: none;
    margin-bottom: 1.5rem;
}

div[data-testid="stDataFrame"] { border-radius: 8px; overflow: hidden; border: 1px solid #e2e8f0 !important; }
div.stButton > button {
    background: linear-gradient(135deg, #059669, #10b981) !important;
    color: white !important; border: none !important;
    padding: 0.5rem 1.5rem !important; border-radius: 8px !important;
    font-weight: 600 !important; font-size: 0.88rem !important;
    transition: all 0.2s ease !important;
}
div.stButton > button:hover { opacity: 0.9 !important; transform: translateY(-1px) !important; }
div[data-testid="stProgressBar"] > div { background: #10b981 !important; }
hr { border-color: #e2e8f0 !important; margin: 1.2rem 0 !important; }

button[data-baseweb="tab"] {
    background-color: #f1f5f9 !important;
    color: #475569 !important;
    border: none !important;
    border-bottom: 3px solid transparent !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 500 !important;
    font-size: 0.9rem !important;
    padding: 0.75rem 1.5rem !important;
    transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1) !important;
    margin-right: 0.5rem !important;
    border-radius: 8px 8px 0 0 !important;
}
button[data-baseweb="tab"]:hover {
    background-color: #e2e8f0 !important;
    color: #1e293b !important;
}
button[data-baseweb="tab"][aria-selected="true"] {
    background-color: white !important;
    color: #059669 !important;
    border-bottom: 3px solid #10b981 !important;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05) !important;
}
[data-testid="stTabs"] {
    border-top: 1px solid #e2e8f0 !important;
    padding-top: 1.2rem !important;
}
[role="tabpanel"] {
    padding: 1.5rem 1.5rem 2rem !important;
    background: #f0efed !important;
    border-radius: 0 0 12px 12px !important;
}
</style>
""", unsafe_allow_html=True)

# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="padding:1.2rem 0.5rem 1rem; border-bottom:1px solid #1e293b; margin-bottom:1rem;">
        <div style="font-size:1.1rem;font-weight:700;color:#f8fafc;letter-spacing:-0.02em;">🚀 Project Up</div>
        <div style="font-size:0.72rem;color:#64748b;margin-top:3px;">Short-Term Bullish Screener</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div style="padding:0.5rem;font-size:0.78rem;color:#94a3b8;line-height:1.6;">
    <b style="color:#f1f5f9;">How it works</b><br><br>
    ① Fetches all NSE equity stocks from NSE<br>
    ② Filters: Market Cap ₹1000 Cr – ₹50,000 Cr + Price > 200 EMA<br>
    ③ Scores 10 Price-Volume Action (PVA) signals<br>
    ④ Shows top 15 with highest probability to go up in 1–7 days
    <br><br>
    <b style="color:#f1f5f9;">PVA signals:</b> candle patterns, volume confirmation, accumulation — no lagging indicators (RSI/MACD/EMA).
    <br><br>
    <b style="color:#f1f5f9;">First run</b> downloads market cap for ~500–700 stocks (~3–5 min). Subsequent runs use the 7-day cache.
    </div>
    """, unsafe_allow_html=True)

# ── Top Navbar ─────────────────────────────────────────────────────────────────
st.markdown("""
<div class="top-navbar">
    <div>
        <div class="nav-title">🚀 Project Up</div>
        <div class="nav-subtitle">NSE Short-Term Bullish Screener — NSE Setup Screener &nbsp;·&nbsp; <span style="font-size:0.72rem;opacity:0.7;">powered by Zerodha + yfinance</span></div>
    </div>
    <div style="display:flex;gap:8px;align-items:center;">
        <a href="https://chartink.com/dashboard/423410" target="_blank" style="background:#10b981;color:#ecfdf5;padding:5px 14px;border-radius:20px;font-size:0.75rem;font-weight:600;letter-spacing:0.03em;text-decoration:none;">Chartink</a>
        <span class="nav-badge">Mkt Cap ₹1000 Cr – ₹50,000 Cr · Above 200 EMA</span>
        <span class="nav-badge">Top 15 setups · Backtest included</span>
    </div>
</div>
<div class="content-wrap" style="padding-bottom:0">
""", unsafe_allow_html=True)

# ── Cache helpers ──────────────────────────────────────────────────────────────
_DIR = _os.path.dirname(_os.path.abspath(__file__))
_UNIVERSE_CACHE = _os.path.join(_DIR, "universe_cache.json")
_MCAP_CACHE     = _os.path.join(_DIR, "mcap_cache.json")

def _load_json(path):
    try:
        with open(path, encoding="utf-8") as f:
            return _json.load(f)
    except Exception:
        return {}

def _save_json(path, data):
    try:
        with open(path, "w", encoding="utf-8") as f:
            _json.dump(data, f)
    except Exception:
        pass

def _cache_age_days(data):
    try:
        return (_dt.date.today() - _dt.date.fromisoformat(data.get("updated", "2000-01-01"))).days
    except Exception:
        return 999

# ── Universe fetching ──────────────────────────────────────────────────────────
@st.cache_data(ttl=86400, show_spinner=False)
def _fetch_universe():
    cache = _load_json(_UNIVERSE_CACHE)
    if cache.get("symbols") and _cache_age_days(cache) < 7:
        return cache["symbols"], cache.get("names", {}), "Cache"

    try:
        import requests, io
        # NSE equity master — clean list of all NSE-listed equity stocks (no bonds/NCDs)
        r = requests.get(
            "https://archives.nseindia.com/content/equities/EQUITY_L.csv",
            timeout=25,
        )
        r.raise_for_status()
        df = pd.read_csv(io.StringIO(r.text))
        sym_col  = df.columns[0]
        name_col = next((c for c in df.columns if "NAME" in c.upper()), None)
        symbols = sorted(str(s).strip() for s in df[sym_col].dropna() if str(s).strip())
        names = {}
        if name_col:
            for _, row in df.iterrows():
                s = str(row[sym_col]).strip()
                n = str(row[name_col]).strip()
                if s and n and n.lower() != "nan":
                    names[s] = n.title()
        if len(symbols) >= 100:
            _save_json(_UNIVERSE_CACHE, {
                "updated": str(_dt.date.today()),
                "symbols": symbols,
                "names": names,
            })
            return symbols, names, "NSE Equity List (Live)"
    except Exception:
        pass

    if cache.get("symbols"):
        return cache["symbols"], cache.get("names", {}), "Cache (offline)"
    return [], {}, "Error"

# ── Price history download (cached 1 hour so page refreshes don't re-download) ─

def _nse_market_open():
    """True if NSE regular session is running (9:15–15:30 IST, Mon–Fri)."""
    try:
        import pytz, datetime as _datetime
        from datetime import time as dtime
        ist = pytz.timezone("Asia/Kolkata")
        now = _datetime.datetime.now(ist)
        if now.weekday() >= 5:
            return False
        t = now.time()
        return dtime(9, 15) <= t <= dtime(15, 30)
    except Exception:
        return False

@st.cache_data(ttl=120, show_spinner=False)
def _fetch_live_intraday(tickers_tuple):
    """Download today's 5-min bars; return {sym_ns: price}."""
    import yfinance as yf
    result = {}
    tickers = list(tickers_tuple)
    BATCH = 400
    try:
        for i in range(0, len(tickers), BATCH):
            batch = tickers[i:i+BATCH]
            try:
                data = yf.download(batch, period="1d", interval="5m",
                                   auto_adjust=True, progress=False, prepost=False, threads=True)
                if data.empty:
                    continue
                close_df = data["Close"] if isinstance(data.columns, pd.MultiIndex) else data[["Close"]]
                for col in close_df.columns:
                    s = close_df[col].dropna()
                    if not s.empty:
                        result[str(col)] = float(s.iloc[-1])
            except Exception:
                pass
    except Exception:
        pass
    return result

@st.cache_data(ttl=3600, show_spinner=False)
def _download_price_history(tickers_tuple):
    import yfinance as yf
    tickers = list(tickers_tuple)
    BATCH = 400
    all_close, all_high, all_low, all_vol, all_open = {}, {}, {}, {}, {}
    batches = [tickers[i:i+BATCH] for i in range(0, len(tickers), BATCH)]
    for batch in batches:
        try:
            dh = yf.download(batch, period="1y", auto_adjust=True, progress=False, threads=True)
            if dh.empty:
                continue
            for field, store in [("Close", all_close), ("High", all_high),
                                   ("Low", all_low), ("Volume", all_vol), ("Open", all_open)]:
                try:
                    sub = dh[field]
                except KeyError:
                    continue
                if isinstance(sub, pd.Series):
                    s = sub.dropna()
                    if len(s) >= 60:
                        store[batch[0]] = list(s.astype(float))
                else:
                    for col in sub.columns:
                        s = sub[col].dropna()
                        if len(s) >= 60:
                            store[col] = list(s.astype(float))
        except Exception:
            pass
    return all_close, all_high, all_low, all_vol, all_open

# ── Technical indicator helpers ────────────────────────────────────────────────
def _ema_series(prices, period):
    if len(prices) < period:
        return []
    k = 2.0 / (period + 1)
    val = sum(prices[:period]) / period
    out = [val]
    for p in prices[period:]:
        val = val * (1 - k) + p * k
        out.append(val)
    return out

def _ema_val(prices, period):
    s = _ema_series(prices, period)
    return s[-1] if s else None

def _rsi_wilder(prices, period=14):
    if len(prices) < period + 1:
        return 50.0
    gains  = [max(prices[i] - prices[i-1], 0) for i in range(1, len(prices))]
    losses = [max(prices[i-1] - prices[i], 0) for i in range(1, len(prices))]
    ag = sum(gains[:period])  / period
    al = sum(losses[:period]) / period
    for g, l in zip(gains[period:], losses[period:]):
        ag = (ag * (period - 1) + g) / period
        al = (al * (period - 1) + l) / period
    return 100 - (100 / (1 + ag / max(al, 1e-10)))

def _macd(prices):
    """Returns (macd_val, signal_val, hist_now, hist_prev)."""
    e12 = _ema_series(prices, 12)
    e26 = _ema_series(prices, 26)
    if len(e12) < 1 or len(e26) < 1:
        return None, None, 0, 0
    n = min(len(e12), len(e26))
    macd_line = [a - b for a, b in zip(e12[-n:], e26[-n:])]
    sig = _ema_series(macd_line, 9)
    if not sig:
        return macd_line[-1], None, 0, 0
    hist = [m - s for m, s in zip(macd_line[-len(sig):], sig)]
    h_now  = hist[-1]  if hist       else 0
    h_prev = hist[-2]  if len(hist) >= 2 else 0
    return macd_line[-1], sig[-1], h_now, h_prev

# ── Market cap helpers ─────────────────────────────────────────────────────────
def _get_mcap(sym_ns, mcap_data):
    today = str(_dt.date.today())
    entry = mcap_data.get(sym_ns)
    if entry:
        try:
            age = (_dt.date.today() - _dt.date.fromisoformat(entry["date"])).days
            if age < 7:
                return entry["mcap"]
        except Exception:
            pass
    try:
        import yfinance as yf
        fi = yf.Ticker(sym_ns).fast_info
        mc = fi.market_cap or 0
    except Exception:
        mc = 0
    mcap_data[sym_ns] = {"mcap": mc, "date": today}
    return mc

# ── History export helper ──────────────────────────────────────────────────────
def _write_formatted_excel(path, sheets):
    from openpyxl import Workbook
    from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
    HDR_FILL  = PatternFill("solid", fgColor="1D4ED8")
    HDR_FONT  = Font(color="FFFFFF", bold=True, size=10)
    ALT_FILL  = PatternFill("solid", fgColor="EFF6FF")
    POS_FILL  = PatternFill("solid", fgColor="DCFCE7")
    NEG_FILL  = PatternFill("solid", fgColor="FEE2E2")
    SCR_HI    = PatternFill("solid", fgColor="D1FAE5")
    SCR_MED   = PatternFill("solid", fgColor="FEF9C3")
    ROW_GREEN = PatternFill("solid", fgColor="DCFCE7")
    THIN      = Side(style="thin", color="E2E8F0")
    BORDER    = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
    CENTER    = Alignment(horizontal="center", vertical="center")
    wb = Workbook()
    wb.remove(wb.active)
    for sheet_name, df in sheets.items():
        ws = wb.create_sheet(title=sheet_name[:31])
        if df.empty:
            ws["A1"] = "No data"; continue
        cols = list(df.columns)
        for ci, col in enumerate(cols, 1):
            c = ws.cell(row=1, column=ci, value=col)
            c.fill = HDR_FILL; c.font = HDR_FONT
            c.alignment = CENTER; c.border = BORDER
        ws.row_dimensions[1].height = 24
        ws.freeze_panes = "A2"
        _TICK_COLS_XL = ["Prior Uptrend", "3D Squeeze", "Net Accum", "Rising Lows", "Entry Trigger"]
        score_col_name = next((c for c in cols if c in ("Score /10", "Score /9", "Score")), None)
        for ri, (_, row) in enumerate(df.iterrows(), 2):
            is_all_green = bool([c for c in _TICK_COLS_XL if c in cols]) and all(str(row.get(c, "")) == "✅" for c in _TICK_COLS_XL if c in cols)
            for ci, col in enumerate(cols, 1):
                val = row[col]
                c = ws.cell(row=ri, column=ci, value=val)
                c.border = BORDER; c.alignment = CENTER
                if is_all_green:
                    c.fill = ROW_GREEN
                    c.font = Font(color="166534", bold=True, size=10)
                else:
                    if ri % 2 == 0:
                        c.fill = ALT_FILL
                    if "%" in str(col) and col not in ("Score /10",):
                        try:
                            fv = float(val)
                            c.fill = POS_FILL if fv > 0 else NEG_FILL
                        except (TypeError, ValueError):
                            pass
                    if col in ("Score /10", "Score /9", "Score"):
                        try:
                            sv = float(val)
                            c.fill = SCR_HI if sv >= 7 else SCR_MED
                            c.font = Font(bold=True, size=10)
                        except (TypeError, ValueError):
                            pass
        for ci, col in enumerate(cols, 1):
            ml = max((len(str(ws.cell(r, ci).value or "")) for r in range(1, ws.max_row + 1)), default=8)
            ws.column_dimensions[get_column_letter(ci)].width = min(ml + 3, 28)
    wb.save(path)

# ── Main UI ────────────────────────────────────────────────────────────────────
st.markdown('<div class="section-body">', unsafe_allow_html=True)


def _load_history_section(section_key):
    """Load a section from today's (or last Friday's on weekends) history.xlsx sheet. Returns (rows, date) or ([], None)."""
    import os as _ose, datetime as _dt
    _hist = _ose.path.join(_ose.path.dirname(_ose.path.abspath(__file__)), "history.xlsx")
    _today = _dt.date.today()
    _wd = _today.weekday()
    if _wd == 5:    # Saturday → Friday
        _lookup = str(_today - _dt.timedelta(days=1))
    elif _wd == 6:  # Sunday → Friday
        _lookup = str(_today - _dt.timedelta(days=2))
    else:
        _lookup = str(_today)
    if not _ose.path.exists(_hist):
        return [], None
    try:
        import openpyxl as _oxl
        _wb = _oxl.load_workbook(_hist, read_only=True, data_only=True)
        if _lookup not in _wb.sheetnames:
            return [], None
        _ws = _wb[_lookup]
        _raw = list(_ws.iter_rows(values_only=True))
        _yn = {"Yes": "✅", "No": "❌"}
        _tick_cols = {"Prior Uptrend", "3D Squeeze", "Net Accum", "Rising Lows", "Entry Trigger"}
        for _si, _row in enumerate(_raw):
            if _row[0] and section_key in str(_row[0]).upper():
                _hdrs = [str(v).strip() for v in _raw[_si + 1] if v is not None and str(v).strip() not in ("None", "")]
                _rows = []
                for _dr in _raw[_si + 2:]:
                    if not _dr[0]:
                        break
                    _d = {_hdrs[_ci]: _dr[_ci] for _ci in range(len(_hdrs)) if _ci < len(_dr)}
                    if not _d.get("Stock"):
                        break
                    for _c in _tick_cols:
                        if _c in _d:
                            _d[_c] = _yn.get(str(_d[_c]), _d[_c])
                    _stk = str(_d["Stock"]).strip()
                    _d["Stock"] = f"https://www.tradingview.com/chart/?symbol=NSE:{_stk}"
                    _rows.append(_d)
                return _rows, _lookup
    except Exception:
        pass
    return [], None


tab1, tab4, tab5, tab2, tab3, tab6 = st.tabs(["🚀 Upside Setup", "🔍 Bottom Formation", "📦 Consolidation", "🏆 Top Performers", "📊 Backtest (Last 10 Days)", "📅 History"])

# ── TAB 1: SCREENER ────────────────────────────────────────────────────────────
with tab1:
    st.caption(
        "Screens all NSE stocks (Mkt Cap ₹1000 Cr – ₹50,000 Cr, Price > 200 EMA) and finds stocks "
        "consolidating quietly — low volume, tight range, sellers absent — before the next leg up. "
        "Best for 1–7 day upside trades."
    )

    # Auto-load from today's history.xlsx when market is closed
    if not _nse_market_open() and "up_data" not in st.session_state:
        _auto_up, _auto_up_dt = _load_history_section("UPSIDE SETUP")
        if _auto_up:
            st.session_state["up_data"] = _auto_up
            st.session_state["up_requested"] = True
            st.session_state["up_from_history"] = _auto_up_dt

    if st.button("🚀 Find Top Upside Setups", key="run_screener"):
        st.session_state.pop("up_data", None)
        st.session_state.pop("up_from_history", None)
        if not _nse_market_open():
            _auto_up, _auto_up_dt = _load_history_section("UPSIDE SETUP")
            if _auto_up:
                st.session_state["up_data"] = _auto_up
                st.session_state["up_from_history"] = _auto_up_dt
        st.session_state["up_requested"] = True

    if st.session_state.get("up_from_history"):
        st.caption(f"🕐 Market closed — showing 3PM export data from {st.session_state['up_from_history']}")

    if st.session_state.get("up_requested"):
        if "up_data" not in st.session_state:
            with st.spinner("Fetching stock universe from NSE…"):
                symbols, names, src = _fetch_universe()

            if not symbols:
                st.error("Could not fetch stock universe. Check your internet connection.")
                st.stop()

            tickers = [f"{s}.NS" for s in symbols]
            st.info(f"Universe: **{len(tickers)} NSE equity stocks** ({src}). Loading 1Y price history…")

            with st.spinner("Downloading price history (cached for 1 hour)…"):
                all_close, all_high, all_low, all_vol, all_open = _download_price_history(tuple(tickers))

            # Live prices during market hours
            _live_up = {}
            if _nse_market_open():
                with st.spinner("Fetching live prices…"):
                    _live_up = _fetch_live_intraday(tuple(tickers))
                st.caption(f"🟢 Live prices active for {len(_live_up)} stocks")
            else:
                st.caption("🕐 Market closed — using last session close")

            ema200_pass = []
            for sym_ns in all_close:
                c = all_close[sym_ns]
                if len(c) < 200:
                    continue
                e200 = _ema_val(c, 200)
                if e200 and c[-1] > e200:
                    ema200_pass.append(sym_ns)

            st.info(f"**{len(ema200_pass)} stocks** pass the 200 EMA filter. Fetching market cap data (cached 7 days)…")

            mcap_data = _load_json(_MCAP_CACHE)
            mcap_pass = []
            prog_mc = st.progress(0, text="Checking market caps…")

            for mi, sym_ns in enumerate(ema200_pass):
                prog_mc.progress((mi + 1) / len(ema200_pass), text=f"Market cap {mi+1}/{len(ema200_pass)}: {sym_ns}…")
                mc = _get_mcap(sym_ns, mcap_data)
                if 10_000_000_000 <= mc < 500_000_000_000:
                    mcap_pass.append((sym_ns, mc))
                if (mi + 1) % 50 == 0:
                    _save_json(_MCAP_CACHE, mcap_data)

            _save_json(_MCAP_CACHE, mcap_data)
            prog_mc.empty()

            # ── Step 5: Score setup signals ───────────────────────────────────────
            rows = []
            for sym_ns, mc in mcap_pass:
                try:
                    sym = sym_ns.replace(".NS", "")
                    c = all_close[sym_ns]
                    h = all_high.get(sym_ns, [])
                    l = all_low.get(sym_ns, [])
                    v = all_vol.get(sym_ns, [])

                    if len(c) < 60 or len(h) < 11 or len(l) < 11 or len(v) < 20:
                        continue

                    price = _live_up.get(sym_ns, c[-1])
                    e200  = _ema_val(c, 200)
                    e20   = _ema_val(c, 20)
                    e50   = _ema_val(c, 50)
                    if not (e200 and e20 and e50):
                        continue
                    above_200_pct = round((price - e200) / e200 * 100, 1)

                    avgv20    = sum(v[-20:]) / 20
                    vol_ratio = round(v[-1] / avgv20, 2) if avgv20 else 0.0
                    day_range = max(h[-1] - l[-1], 0.01)

                    high52 = max(h[-252:]) if len(h) >= 252 else max(h)
                    rsi14  = _rsi_wilder(c)
                    if not (50 <= rsi14 <= 68):
                        continue
                    if price < high52 * 0.75:
                        continue

                    vol_dryup       = bool(avgv20 and v[-1] < avgv20 * 0.70)
                    vcp_contraction = bool(len(v) >= 3 and v[-3] > v[-2] > v[-1])
                    squeeze3        = bool(len(h) >= 3 and len(l) >= 3 and
                                          (max(h[-3:]) - min(l[-3:])) / price < 0.04)
                    prior_up        = bool(len(c) >= 61 and c[-1] > c[-31] and c[-1] > c[-16] and c[-1] > c[-61])

                    up_v10 = dn_v10 = 0.0
                    for i in range(max(1, len(c) - 10), len(c)):
                        if c[i] > c[i-1]:
                            up_v10 += v[i]
                        else:
                            dn_v10 += v[i]
                    net_accum = up_v10 > dn_v10 * 1.2

                    weak_selling = True
                    for i in range(max(1, len(c) - 5), len(c)):
                        if c[i] < c[i-1] and avgv20 and v[i] >= avgv20 * 0.55:
                            weak_selling = False
                            break

                    rising_lows    = bool(len(l) >= 7 and l[-1] > l[-4] and l[-4] > l[-7])
                    avg_close_pos  = sum(
                        (c[i] - l[i]) / max(h[i] - l[i], 0.01)
                        for i in range(-3, 0)
                    ) / 3
                    bullish_closes = avg_close_pos >= 0.55
                    at_support     = (
                        (-0.01 <= (price / e20 - 1) <= 0.02) or
                        (-0.01 <= (price / e50 - 1) <= 0.015)
                    )
                    entry_trigger  = bool(
                        len(v) >= 2 and len(c) >= 2 and
                        v[-1] > v[-2] and c[-1] > c[-2]
                    )

                    score = sum([
                        vol_dryup, vcp_contraction, squeeze3, prior_up,
                        net_accum, weak_selling, rising_lows,
                        bullish_closes, at_support, entry_trigger,
                    ])

                    if score >= 6:
                        low5     = min(l[-5:]) if len(l) >= 5 else l[-1]
                        buy_lo   = round(price * 0.995, 2)
                        buy_hi   = round(price * 1.005, 2)
                        stop     = round(low5 * 0.99, 2)
                        target   = round(min(price * 1.07, high52 * 0.995), 2)
                        risk     = round((price - stop) / price * 100, 1)
                        reward   = round((target - price) / price * 100, 1)
                        rr       = round(reward / risk, 1) if risk > 0 else 0.0

                        rows.append({
                            "Stock":          f"https://www.tradingview.com/chart/?symbol=NSE:{sym}",
                            "Company":        names.get(sym, sym),
                            "Price (₹)":      round(price, 2),
                            "Mkt Cap (Cr)":   round(mc / 1e7),
                            "Above 200 EMA%": above_200_pct,
                            "Vol Ratio":      vol_ratio,
                            "Prior Uptrend":  "✅" if prior_up      else "❌",
                            "3D Squeeze":     "✅" if squeeze3      else "❌",
                            "Net Accum":      "✅" if net_accum     else "❌",
                            "Rising Lows":    "✅" if rising_lows   else "❌",
                            "Entry Trigger":  "✅" if entry_trigger else "❌",
                            "Score /10":      score,
                            "Buy Zone":       f"₹{buy_lo}–{buy_hi}",
                            "Target (₹)":    target,
                            "Stop (₹)":      stop,
                            "R:R":            rr,
                        })
                except Exception:
                    pass

            st.session_state["up_data"] = rows
            st.session_state["up_universe_count"] = len(tickers)
            st.session_state["up_ema_count"]      = len(ema200_pass)
            st.session_state["up_mcap_count"]     = len(mcap_pass)

        rows = st.session_state.get("up_data", [])

        if rows:
            df = (
                pd.DataFrame(rows)
                .sort_values(["Score /10", "Vol Ratio", "Mkt Cap (Cr)"],
                             ascending=[False, False, False])
                .head(15)
                .reset_index(drop=True)
            )
            df.index += 1

            u_count  = st.session_state.get("up_universe_count", 0)
            e_count  = st.session_state.get("up_ema_count", 0)
            mc_count = st.session_state.get("up_mcap_count", 0)
            strong   = (df["Score /10"] >= 8).sum()

            c1, c2, c3, c4 = st.columns(4)
            for col, label, val in [
                (c1, "Universe",          f"{u_count:,} stocks"),
                (c2, "Above 200 EMA",     f"{e_count:,} stocks"),
                (c3, "Mkt Cap ≥ 1000 Cr", f"{mc_count:,} stocks"),
                (c4, "High Conviction",   f"{strong} setups (≥ 8/10)"),
            ]:
                col.markdown(f"""<div style="background:white;border-left:3px solid #10b981;border-radius:7px;padding:6px 12px;box-shadow:0 1px 3px rgba(0,0,0,0.07);">
<div style="font-size:0.72rem;color:#64748b;text-transform:uppercase;letter-spacing:0.05em;font-weight:600;">{label}</div>
<div style="font-size:1.0rem;font-weight:700;color:#0f172a;margin-top:2px;">{val}</div></div>""", unsafe_allow_html=True)

            st.markdown(
                f"**{len(df)} top setups** from {mc_count} qualifying stocks  •  "
                f"**{strong} high-conviction** (Score ≥ 8/10)"
            )

            _TICK_COLS = ["Prior Uptrend", "3D Squeeze", "Net Accum", "Rising Lows", "Entry Trigger"]

            def _hl_up_all_green(row):
                _present = [c for c in _TICK_COLS if c in row.index]
                if _present and all(str(row.get(c, "")) == "✅" for c in _present):
                    return [
                        "background-color:#dcfce7;color:#166534;font-weight:700" if col == "Stock" else ""
                        for col in row.index
                    ]
                return [""] * len(row)

            st.dataframe(
                df.style.apply(_hl_up_all_green, axis=1),
                use_container_width=True,
                height=min(700, 56 + len(df) * 35),
                column_config={
                    "Stock":          st.column_config.LinkColumn("Stock", display_text=r"symbol=NSE:([^&]+)", pinned=True),
                    "Company":        st.column_config.TextColumn("Company"),
                    "Price (₹)":     st.column_config.NumberColumn("Price (₹)",       format="₹%.2f"),
                    "Mkt Cap (Cr)":  st.column_config.NumberColumn("Mkt Cap (Cr)",    format="₹%,d Cr"),
                    "Above 200 EMA%": st.column_config.NumberColumn("Above 200 EMA",  format="+%.1f%%"),
                    "Vol Ratio":     st.column_config.NumberColumn("Vol Ratio",       format="%.2fx"),
                    "Prior Uptrend": st.column_config.TextColumn("Prior Uptrend"),
                    "3D Squeeze":    st.column_config.TextColumn("3D Squeeze"),
                    "Net Accum":     st.column_config.TextColumn("Net Accum (10D)"),
                    "Rising Lows":   st.column_config.TextColumn("Rising Lows"),
                    "Entry Trigger": st.column_config.TextColumn("Entry Trigger"),
                    "Score /10":     st.column_config.NumberColumn("Score /10",       format="%d ⭐"),
                    "Buy Zone":      st.column_config.TextColumn("Buy Zone"),
                    "Target (₹)":   st.column_config.NumberColumn("Target (₹)",      format="₹%.2f"),
                    "Stop (₹)":     st.column_config.NumberColumn("Stop (₹)",        format="₹%.2f"),
                    "R:R":           st.column_config.NumberColumn("Reward:Risk",     format="%.1f:1"),
                },
            )

            st.caption(f"📁 Saved to history.xlsx — {len(df)} stocks logged for today ({_dt.date.today()})")

            with st.expander("ℹ️ How Project Up works"):
                st.markdown("""
**Filters applied before scoring:**
- Market Cap > ₹1000 Cr — avoids illiquid small caps
- Price above 200 EMA — in a long-term uptrend

**10 Setup Detection Signals — Score /10:**

| # | Signal | What it checks |
|---|---|---|
| 1 | **Vol Dry-Up** | Today's volume < 70% of 20-day avg — sellers absent |
| 2 | **Vol at 5-Day Low** | Today is the quietest day in 5 sessions — maximum dryness |
| 3 | **3-Day Squeeze** | Last 3 days' range < 4% of price — coiling, spring loaded |
| 4 | **Prior Uptrend** | Close today > close 15 days ago — was rising before this pause |
| 5 | **Strong Net Accum (10D)** | Buying volume > 120% of selling volume over 10 sessions — smart money in |
| 6 | **Weak Selling (5D)** | Down days in last 5 had below-avg volume — no real distribution |
| 7 | **Rising Lows** | Low today > low 4 days ago > low 7 days ago — floor rising |
| 8 | **Avg Bullish Close (3D)** | Buyers consistently closing in top half of range for 3 days |
| 9 | **At Support** | Within ±range of 20 EMA or 50 EMA — sitting on natural support |
| 10 | **Entry Trigger** | Volume expanding AND closing up today — compression ending, move beginning |

**Score /10** — min 5 to appear. High-conviction = 8+.
**Stop ₹** — just below 5-day low (structure-based).
**Target ₹** — lesser of +7% from close or 52-week high.
⚠️ For informational purposes only — not financial advice.
""")
        else:
            st.info("No stocks met all criteria right now. Try again at or after market close (3:30 PM IST).")

# ── Shared helper: compute and save today's top movers ────────────────────────
def _refresh_top_performers(progress_placeholder=None):
    """Download 5-day prices for all NSE symbols and save top 50 daily movers."""
    import yfinance as _yf_top, datetime as _dt2
    symbols, names, _ = _fetch_universe()
    if not symbols:
        return None, "Could not fetch stock universe."
    tickers = [f"{s}.NS" for s in symbols]
    BATCH, rows = 400, []
    batches = [tickers[i:i+BATCH] for i in range(0, len(tickers), BATCH)]
    for bi, batch in enumerate(batches):
        if progress_placeholder:
            progress_placeholder.progress(
                (bi + 1) / len(batches),
                text=f"Downloading 5-day price data — batch {bi+1}/{len(batches)}…"
            )
        try:
            dh = _yf_top.download(batch, period="5d", auto_adjust=True, progress=False, threads=True)
            if dh.empty:
                continue
            close_df = dh["Close"] if isinstance(dh.columns, pd.MultiIndex) else dh
            if isinstance(close_df, pd.Series):
                close_df = close_df.to_frame(name=batch[0])
            for sym_ns in batch:
                if sym_ns not in close_df.columns:
                    continue
                s = close_df[sym_ns].dropna()
                if len(s) < 2:
                    continue
                price = float(s.iloc[-1])
                prev  = float(s.iloc[-2])
                if prev <= 0 or price < 1:
                    continue
                chg_pct = round((price - prev) / prev * 100, 2)
                if abs(chg_pct) > 40:
                    continue
                rows.append({"Stock": sym_ns.replace(".NS", ""), "Change %": chg_pct, "Price (₹)": round(price, 2)})
        except Exception:
            pass
    if progress_placeholder:
        progress_placeholder.empty()
    if not rows:
        return None, "No price data returned."
    _today = _dt2.date.today()
    while _today.weekday() >= 5:
        _today -= _dt2.timedelta(days=1)
    date_str = str(_today)
    df_today = (pd.DataFrame(rows).sort_values("Change %", ascending=False).head(50).reset_index(drop=True))
    df_today.index += 1
    _dtp = _os.path.join(_DIR, "dailyTop.xlsx")
    existing = {}
    if _os.path.exists(_dtp):
        try:
            _xl = pd.ExcelFile(_dtp)
            for _sh in _xl.sheet_names:
                existing[_sh] = _xl.parse(_sh)
        except Exception:
            pass
    existing[date_str] = df_today
    sorted_dates = sorted(existing.keys())[-30:]
    _write_formatted_excel(_dtp, {d: existing[d] for d in sorted_dates})
    top_gain = df_today["Change %"].iloc[0] if not df_today.empty else 0
    return df_today, f"Saved — {len(df_today)} stocks · Top gain: {top_gain:+.2f}%"

# ── TAB 2: TOP PERFORMERS ─────────────────────────────────────────────────────
with tab2:
    st.caption(
        "Top 50 daily movers for each of the last 7 trading days — most recent date shown first. "
        "Expand any date to see its full stock list with Change % and Price."
    )

    _daily_top_path = _os.path.join(_DIR, "dailyTop.xlsx")

    # Determine today's trading date (roll back over weekends)
    _tp_today = _dt.date.today()
    while _tp_today.weekday() >= 5:
        _tp_today -= _dt.timedelta(days=1)
    _tp_today_str = str(_tp_today)

    # IST time (UTC+5:30) — fetch live if weekday before 3 PM
    _ist_now = _dt.datetime.utcnow() + _dt.timedelta(hours=5, minutes=30)
    _fetch_live = (_ist_now.weekday() < 5) and (_ist_now.time() < _dt.time(15, 0))

    # Check if today's sheet already exists in the Excel
    _has_today = False
    if _os.path.exists(_daily_top_path):
        try:
            _has_today = _tp_today_str in pd.ExcelFile(_daily_top_path).sheet_names
        except Exception:
            pass

    # Fetch from market: always during market hours (before 3 PM), or if Excel missing today's data
    if _fetch_live or not _has_today:
        _fetch_label = "Market open — fetching live data…" if _fetch_live else "Today's data not in Excel — fetching from market…"
        with st.spinner(_fetch_label):
            _prog_auto = st.progress(0, text="Downloading 5-day price data…")
            _, _auto_msg = _refresh_top_performers(progress_placeholder=_prog_auto)
        st.caption(f"Live fetch: {_auto_msg}" if _fetch_live else f"Auto-fetched: {_auto_msg}")

    if not _os.path.exists(_daily_top_path):
        st.warning("No data available — check your internet connection and reload.")
    else:
        try:
            xl_dt      = pd.ExcelFile(_daily_top_path)
            all_sheets = sorted([s for s in xl_dt.sheet_names if s[:4].isdigit()])
            last7      = all_sheets[-7:]          # oldest → newest
            dates_desc = list(reversed(last7))    # newest → oldest for display

            # ── Overall summary strip ─────────────────────────────────────────
            # Collect a quick count per date so we can show badges
            date_counts = {}
            date_frames = {}
            for d in last7:
                df_d = xl_dt.parse(d)
                df_d.columns = [str(c).strip() for c in df_d.columns]
                df_d = df_d.dropna(subset=["Stock"]) if "Stock" in df_d.columns else df_d
                date_frames[d] = df_d
                date_counts[d] = len(df_d)

            total_unique = len({
                str(r).strip()
                for df in date_frames.values()
                for r in df.get("Stock", [])
                if pd.notna(r)
            })

            sc1, sc2, sc3 = st.columns(3)
            for col, label, val in [
                (sc1, "Days Covered",   f"{len(last7)} trading days"),
                (sc2, "Unique Stocks",  f"{total_unique} stocks"),
                (sc3, "Period",         f"{last7[0]}  →  {last7[-1]}"),
            ]:
                col.markdown(
                    f'<div style="background:white;border-left:3px solid #10b981;border-radius:7px;'
                    f'padding:6px 12px;box-shadow:0 1px 3px rgba(0,0,0,0.07);margin-bottom:6px;">'
                    f'<div style="font-size:0.72rem;color:#64748b;text-transform:uppercase;'
                    f'letter-spacing:0.05em;font-weight:600;">{label}</div>'
                    f'<div style="font-size:1.0rem;font-weight:700;color:#0f172a;margin-top:2px;">{val}</div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )

            st.markdown("")

            # ── One expander per date, most recent expanded by default ────────
            for i, d in enumerate(dates_desc):
                df_day = date_frames.get(d, pd.DataFrame())
                n      = date_counts.get(d, 0)

                try:
                    day_label = _dt.date.fromisoformat(d).strftime("%A, %d %b %Y")
                except Exception:
                    day_label = d

                # Compute best and worst gainer for the header badge
                badge_extra = ""
                if not df_day.empty and "Change %" in df_day.columns:
                    chg = pd.to_numeric(df_day["Change %"], errors="coerce").dropna()
                    if len(chg):
                        badge_extra = f"  ·  Top: +{chg.max():.2f}%  ·  Avg: +{chg.mean():.2f}%"

                header = f"📅  {day_label}  —  {n} stocks{badge_extra}"
                with st.expander(header, expanded=(i == 0)):
                    if df_day.empty or "Stock" not in df_day.columns:
                        st.info("No data for this date.")
                        continue

                    # Clean up and rank
                    df_show = df_day.copy().reset_index(drop=True)
                    df_show.index += 1

                    # Format as strings so columns are left-aligned
                    if "Change %" in df_show.columns:
                        df_show["Change %"] = (
                            pd.to_numeric(df_show["Change %"], errors="coerce")
                            .apply(lambda x: f"{x:+.2f}%" if pd.notna(x) else "")
                        )
                    if "Price (₹)" in df_show.columns:
                        df_show["Price (₹)"] = (
                            pd.to_numeric(df_show["Price (₹)"], errors="coerce")
                            .apply(lambda x: f"₹{x:,.2f}" if pd.notna(x) else "")
                        )

                    # Make stock name a clickable TradingView link
                    df_show["Stock"] = df_show["Stock"].apply(
                        lambda s: f"https://www.tradingview.com/chart/?symbol=NSE:{s}"
                    )

                    # Keep only useful columns in a clean order
                    keep = [c for c in ["Stock", "Change %", "Price (₹)"] if c in df_show.columns]
                    df_show = df_show[keep]

                    col_cfg = {
                        "Stock":     st.column_config.LinkColumn("Stock", display_text=r"symbol=NSE:([^&]+)", pinned=True),
                        "Change %":  st.column_config.TextColumn("Change %"),
                        "Price (₹)": st.column_config.TextColumn("Price (₹)"),
                    }

                    st.dataframe(
                        df_show,
                        use_container_width=True,
                        height=min(850, 56 + len(df_show) * 35),
                        column_config=col_cfg,
                    )

        except Exception as _tp_err:
            st.error(f"Error loading dailyTop.xlsx: {_tp_err}")

# ── TAB 3: BACKTEST ────────────────────────────────────────────────────────────
with tab3:
    st.caption(
        "Checks how past screener picks performed over the next 1, 3, and 5 trading days. "
        "Uses the last 10 pick-dates from history.xlsx."
    )

    if st.button("📊 Run Backtest", key="run_bt"):
        st.session_state.pop("bt_data", None)
        st.session_state["bt_requested"] = True

    if st.session_state.get("bt_requested") and "bt_data" not in st.session_state:
        import yfinance as yf

        hist_path = _os.path.join(_DIR, "history.xlsx")
        if not _os.path.exists(hist_path):
            st.warning("No history.xlsx found. Run the screener first to build pick history.")
            st.session_state.pop("bt_requested", None)
        else:
            xl  = pd.ExcelFile(hist_path)
            raw = pd.concat(
                [xl.parse(s, dtype=str).assign(Date=s) for s in xl.sheet_names],
                ignore_index=True
            )
            raw["Date"]      = pd.to_datetime(raw["Date"], errors="coerce")
            raw["Score /10"] = pd.to_numeric(raw["Score /10"], errors="coerce")
            raw["Price (₹)"] = pd.to_numeric(raw["Price (₹)"], errors="coerce")
            raw = raw.dropna(subset=["Date", "Stock"])

            dates_avail = sorted(raw["Date"].unique())[-15:]
            raw = raw[raw["Date"].isin(dates_avail)]

            bt_tickers = [f"{s}.NS" for s in raw["Stock"].unique().tolist()]
            with st.spinner(f"Downloading forward prices for {len(bt_tickers)} stocks…"):
                try:
                    dh = yf.download(bt_tickers, period="3mo", auto_adjust=True,
                                     progress=False, threads=True)
                    bt_close = {}
                    try:
                        sub = dh["Close"]
                    except KeyError:
                        sub = None
                    if sub is not None:
                        if isinstance(sub, pd.Series):
                            bt_close[bt_tickers[0]] = sub.dropna()
                        else:
                            for col in sub.columns:
                                s = sub[col].dropna()
                                if len(s) > 0:
                                    bt_close[col] = s
                except Exception:
                    bt_close = {}

            today = pd.Timestamp.today().normalize()
            bt_rows = []

            for _, row in raw.iterrows():
                pick_date = row["Date"]
                sym       = row["Stock"]
                tkr       = f"{sym}.NS"

                if tkr not in bt_close:
                    continue

                prices     = bt_close[tkr].sort_index()
                dates_list = list(prices.index)
                # last trading day on or before pick_date (handles weekend picks)
                pick_pos = None
                for i, d in enumerate(dates_list):
                    if d <= pick_date:
                        pick_pos = i
                if pick_pos is None:
                    continue
                pick_px = float(prices.iloc[pick_pos])

                def _fwd(offset):
                    idx = pick_pos + offset
                    if idx >= len(dates_list) or dates_list[idx] > today:
                        return None, None
                    p = float(prices.iloc[idx])
                    return round(p, 2), round((p - pick_px) / pick_px * 100, 2)

                p1, r1 = _fwd(1)
                p3, r3 = _fwd(3)
                p5, r5 = _fwd(5)
                p7, r7 = _fwd(7)

                bt_rows.append({
                    "Date":       str(pick_date.date()),
                    "Stock":      sym,
                    "Company":    row.get("Company", sym),
                    "Score":      row.get("Score /10"),
                    "Pick ₹":     round(pick_px, 2),
                    "D+1 ₹":      p1,   "D+1 %":  r1,
                    "D+3 ₹":      p3,   "D+3 %":  r3,
                    "D+5 ₹":      p5,   "D+5 %":  r5,
                    "D+7 ₹":      p7,   "D+7 %":  r7,
                })

            st.session_state["bt_data"] = bt_rows

    bt_rows = st.session_state.get("bt_data", [])
    if bt_rows:
        bt_df = pd.DataFrame(bt_rows)
        bt_df["Score"] = pd.to_numeric(bt_df["Score"], errors="coerce")
        pending = bt_df[["D+1 %","D+3 %","D+5 %","D+7 %"]].isnull().all(axis=None)
        if pending:
            st.info("Picks found but all forward prices are still pending — markets haven't traded since the last pick date. Check back after the next trading session.")


        def _hr(series):
            v = series.dropna()
            return f"{(v > 0).mean()*100:.1f}%" if len(v) else "N/A"
        def _avg(series):
            v = series.dropna()
            return f"{v.mean():.2f}%" if len(v) else "N/A"

        st.markdown("#### Summary")
        m1, m2, m3, m4, m5, m6, m7 = st.columns(7)
        for col, label, val in [
            (m1, "Total Picks",   len(bt_df)),
            (m2, "Dates Covered", bt_df["Date"].nunique()),
            (m3, "Hit Rate 1D",   _hr(bt_df["D+1 %"])),
            (m4, "Hit Rate 3D",   _hr(bt_df["D+3 %"])),
            (m5, "Hit Rate 5D",   _hr(bt_df["D+5 %"])),
            (m6, "Hit Rate 7D",   _hr(bt_df["D+7 %"])),
            (m7, "Avg Return 7D", _avg(bt_df["D+7 %"])),
        ]:
            col.markdown(f"""<div style="background:white;border-left:3px solid #10b981;border-radius:7px;padding:6px 12px;box-shadow:0 1px 3px rgba(0,0,0,0.07);">
<div style="font-size:0.72rem;color:#64748b;text-transform:uppercase;letter-spacing:0.05em;font-weight:600;">{label}</div>
<div style="font-size:1.0rem;font-weight:700;color:#0f172a;margin-top:2px;">{val}</div></div>""", unsafe_allow_html=True)

        hi = bt_df[bt_df["Score"] >= 8]
        lo = bt_df[bt_df["Score"] <  8]
        if len(hi) and len(lo):
            st.markdown("**Score ≥ 8 vs Score 5–7:**")
            sc1, sc2 = st.columns(2)
            sc1.markdown(
                f"**Score ≥ 8** ({len(hi)} picks)  \n"
                f"Hit Rate — 1D: {_hr(hi['D+1 %'])} · 3D: {_hr(hi['D+3 %'])} · 5D: {_hr(hi['D+5 %'])} · 7D: {_hr(hi['D+7 %'])}  \n"
                f"Avg Return — 1D: {_avg(hi['D+1 %'])} · 3D: {_avg(hi['D+3 %'])} · 5D: {_avg(hi['D+5 %'])} · 7D: {_avg(hi['D+7 %'])}"
            )
            sc2.markdown(
                f"**Score 5–7** ({len(lo)} picks)  \n"
                f"Hit Rate — 1D: {_hr(lo['D+1 %'])} · 3D: {_hr(lo['D+3 %'])} · 5D: {_hr(lo['D+5 %'])} · 7D: {_hr(lo['D+7 %'])}  \n"
                f"Avg Return — 1D: {_avg(lo['D+1 %'])} · 3D: {_avg(lo['D+3 %'])} · 5D: {_avg(lo['D+5 %'])} · 7D: {_avg(lo['D+7 %'])}"
            )

        st.markdown("#### Pick-by-Pick Results")
        disp_cols = ["Date","Stock","Company","Score","Pick ₹",
                     "D+1 ₹","D+1 %","D+3 ₹","D+3 %","D+5 ₹","D+5 %","D+7 ₹","D+7 %"]
        bt_display = (bt_df[[c for c in disp_cols if c in bt_df.columns]]
                      .sort_values("Date", ascending=True))
        st.dataframe(
            bt_display,
            use_container_width=True,
            height=min(700, 56 + len(bt_display) * 35),
            column_config={
                "Pick ₹":  st.column_config.NumberColumn("Pick Price", format="₹%.2f"),
                "D+1 ₹":   st.column_config.NumberColumn("D+1 Price",  format="₹%.2f"),
                "D+3 ₹":   st.column_config.NumberColumn("D+3 Price",  format="₹%.2f"),
                "D+5 ₹":   st.column_config.NumberColumn("D+5 Price",  format="₹%.2f"),
                "D+7 ₹":   st.column_config.NumberColumn("D+7 Price",  format="₹%.2f"),
                "D+1 %":   st.column_config.NumberColumn("D+1 Return", format="%+.2f%%"),
                "D+3 %":   st.column_config.NumberColumn("D+3 Return", format="%+.2f%%"),
                "D+5 %":   st.column_config.NumberColumn("D+5 Return", format="%+.2f%%"),
                "D+7 %":   st.column_config.NumberColumn("D+7 Return", format="%+.2f%%"),
                "Score":   st.column_config.NumberColumn("Score /10",  format="%d"),
            },
        )

        bt_path = _os.path.join(_DIR, "backtest_results.xlsx")
        try:
            def _stats(df, label):
                r = {"Group": label, "Picks": len(df)}
                for h, col in [("1D","D+1 %"),("3D","D+3 %"),("5D","D+5 %"),("7D","D+7 %")]:
                    v = df[col].dropna()
                    r[f"Hit Rate {h}"]   = f"{(v>0).mean()*100:.1f}%" if len(v) else "N/A"
                    r[f"Avg Return {h}"] = f"{v.mean():.2f}%"          if len(v) else "N/A"
                return r

            _RET_COLS = ["D+1 ₹","D+3 ₹","D+5 ₹","D+7 ₹","D+1 %","D+3 %","D+5 %","D+7 %"]
            _KEY_COLS = ["Date", "Stock"]

            def _upsert_up(existing, new):
                if existing is None or len(existing) == 0:
                    return new.copy()
                for df in [existing, new]:
                    for c in _KEY_COLS:
                        if c in df.columns:
                            df[c] = df[c].astype(str).str.strip()
                key_idx = {(r["Date"], r["Stock"]): i for i, r in existing.iterrows()}
                new_rows = []
                for _, row in new.iterrows():
                    k = (str(row["Date"]), str(row["Stock"]))
                    if k in key_idx:
                        ei = key_idx[k]
                        for col in _RET_COLS:
                            if col in row and col in existing.columns:
                                v = row[col]
                                if v is not None and str(v) not in ("—", "nan", "None", ""):
                                    existing.at[ei, col] = v
                    else:
                        new_rows.append(row.to_dict())
                if new_rows:
                    existing = pd.concat([existing, pd.DataFrame(new_rows)], ignore_index=True)
                return existing

            if _os.path.exists(bt_path):
                try:
                    _existing = pd.read_excel(bt_path, sheet_name="Pick Results", dtype=str)
                    combined_bt = _upsert_up(_existing, bt_df.astype(str))
                except Exception:
                    combined_bt = bt_df.astype(str)
            else:
                combined_bt = bt_df.astype(str)

            for col in ["D+1 %", "D+3 %", "D+5 %", "D+7 %"]:
                combined_bt[col] = pd.to_numeric(combined_bt[col], errors="coerce")

            # keep only last 30 days
            combined_bt["Date"] = pd.to_datetime(combined_bt["Date"], errors="coerce")
            cutoff = pd.Timestamp.today() - pd.Timedelta(days=30)
            combined_bt = combined_bt[combined_bt["Date"] >= cutoff]
            combined_bt["Date"] = combined_bt["Date"].dt.strftime("%Y-%m-%d")

            hi_c = combined_bt[pd.to_numeric(combined_bt.get("Score", pd.Series()), errors="coerce") >= 8]
            lo_c = combined_bt[pd.to_numeric(combined_bt.get("Score", pd.Series()), errors="coerce") <  8]

            summary_rows = [_stats(combined_bt, "All Picks")]
            if len(hi_c): summary_rows.append(_stats(hi_c, "Score ≥ 8"))
            if len(lo_c): summary_rows.append(_stats(lo_c, "Score 5–7"))

            _write_formatted_excel(bt_path, {
                "Pick Results": combined_bt,
                "Summary":      pd.DataFrame(summary_rows),
            })
        except Exception:
            pass

        st.caption(f"📁 Saved to backtest_results.xlsx ({len(combined_bt)} total rows)")

# ── TAB 4: BOTTOM FORMATION ────────────────────────────────────────────────────
with tab4:
    st.caption(
        "Finds stocks that pulled back 20–55% from their peak, hit an oversold low, "
        "and are now forming higher lows with RSI diverging upward — the N-pattern bottom "
        "where the move up hasn't started yet. Similar to how SUNTV looked before its 40% run."
    )

    if not _nse_market_open() and "bottom_data" not in st.session_state:
        _auto_bot, _auto_bot_dt = _load_history_section("BOTTOM FORMATION")
        if _auto_bot:
            st.session_state["bottom_data"] = _auto_bot
            st.session_state["bottom_requested"] = True
            st.session_state["bottom_from_history"] = _auto_bot_dt

    if st.button("🔍 Scan Bottom Formations", key="run_bottom"):
        st.session_state.pop("bottom_data", None)
        st.session_state.pop("bottom_from_history", None)
        if not _nse_market_open():
            _auto_bot, _auto_bot_dt = _load_history_section("BOTTOM FORMATION")
            if _auto_bot:
                st.session_state["bottom_data"] = _auto_bot
                st.session_state["bottom_from_history"] = _auto_bot_dt
        st.session_state["bottom_requested"] = True

    if st.session_state.get("bottom_from_history"):
        st.caption(f"🕐 Market closed — showing 3PM export data from {st.session_state['bottom_from_history']}")

    if st.session_state.get("bottom_requested"):
        if "bottom_data" not in st.session_state:
            import yfinance as yf

            mcap_data = _load_json(_MCAP_CACHE)
            uc_data   = _load_json(_UNIVERSE_CACHE)
            names_map = uc_data.get("names", {})

            candidates = [
                k for k, v in mcap_data.items()
                if isinstance(v, dict) and 5_000_000_000 <= v.get("mcap", 0) < 500_000_000_000
            ]

            if not candidates:
                st.warning("Mcap cache is empty — run the Screener tab first to populate it.")
                st.session_state.pop("bottom_requested", None)
                st.stop()

            st.info(f"Scanning **{len(candidates)} stocks** for bottom formation setups…")

            # Live prices during market hours for bottom tab
            _live_bot = {}
            if _nse_market_open():
                with st.spinner("Fetching live prices…"):
                    _live_bot = _fetch_live_intraday(tuple(candidates))
                st.caption(f"🟢 Live prices active for {len(_live_bot)} stocks")
            else:
                st.caption("🕐 Market closed — using last session close")

            BATCH = 200
            batches = [candidates[i:i+BATCH] for i in range(0, len(candidates), BATCH)]
            prog = st.progress(0, text="Downloading price data…")
            bottom_rows = []

            for bi, batch in enumerate(batches):
                prog.progress(
                    (bi + 1) / len(batches),
                    text=f"Batch {bi+1}/{len(batches)} — {len(bottom_rows)} setups found so far…"
                )
                try:
                    dh = yf.download(batch, period="1y", auto_adjust=True,
                                     progress=False, threads=True)
                    if dh.empty:
                        continue
                    close = dh["Close"] if "Close" in dh else dh
                    try: vol_df  = dh["Volume"]
                    except: vol_df = None
                    try: high_df = dh["High"]
                    except: high_df = None
                    try: low_df  = dh["Low"]
                    except: low_df = None
                    if isinstance(close, pd.Series):
                        close = close.to_frame(name=batch[0])

                    for sym_ns in batch:
                        try:
                            s = close[sym_ns].dropna()
                            if len(s) < 100:
                                continue
                            c = list(s.astype(float))
                            v = list(vol_df[sym_ns].dropna().astype(float))   if vol_df  is not None and sym_ns in vol_df.columns  else []
                            h = list(high_df[sym_ns].dropna().astype(float))  if high_df is not None and sym_ns in high_df.columns else c
                            l = list(low_df[sym_ns].dropna().astype(float))   if low_df  is not None and sym_ns in low_df.columns  else c

                            price  = _live_bot.get(sym_ns, c[-1])
                            high52 = max(h[-252:]) if len(h) >= 252 else max(h)
                            low52  = min(l[-252:]) if len(l) >= 252 else min(l)

                            # Pulled back 20–55% from 52-week high
                            pct_off_high = (price - high52) / high52 * 100
                            if not (-55 <= pct_off_high <= -20):
                                continue

                            # Bounced at least 7% off the 52-week low
                            bounce_from_low = (price - low52) / low52 * 100
                            if bounce_from_low < 7:
                                continue

                            # RSI in recovery zone
                            rsi_now = _rsi_wilder(c)
                            if not (40 <= rsi_now <= 65):
                                continue

                            # Find most recent significant low in last 60 days
                            lookback_low = min(60, len(l) - 1)
                            sub_l = l[-lookback_low:]
                            recent_low_val     = min(sub_l)
                            recent_low_sub_idx = len(sub_l) - 1 - sub_l[::-1].index(recent_low_val)
                            days_since_low     = (len(sub_l) - 1) - recent_low_sub_idx
                            recent_low_global  = len(c) - lookback_low + recent_low_sub_idx

                            # RSI divergence vs that recent low
                            rsi_at_low = _rsi_wilder(c[:recent_low_global + 1]) if recent_low_global >= 15 else 50
                            rsi_div    = rsi_now - rsi_at_low
                            if rsi_div < 5 or rsi_at_low >= 42:
                                continue

                            # Higher lows: floor rising
                            if len(l) < 15:
                                continue
                            if not (l[-1] > l[-8] and min(l[-5:]) > l[-15]):
                                continue

                            # Volume drying up in base
                            vol_dry = False
                            if len(v) >= 30:
                                avg_base  = sum(v[-15:]) / 15
                                avg_prior = sum(v[-45:-15]) / 30 if len(v) >= 45 else sum(v[-30:-15]) / 15
                                vol_dry   = avg_base < avg_prior * 0.85

                            e200 = _ema_val(c, 200) if len(c) >= 200 else None
                            pct_from_e200 = round((price - e200) / e200 * 100, 1) if e200 else None
                            approaching_ema = e200 is not None and -12 <= pct_from_e200 <= 3

                            score = sum([
                                vol_dry,
                                rsi_div > 15,
                                bounce_from_low > 15,
                                days_since_low <= 25,
                                approaching_ema,
                                rsi_now > 50,
                                min(l[-5:]) > recent_low_val * 1.03,
                                len(v) >= 5 and v[-1] > sum(v[-6:-1]) / 5,
                                pct_off_high >= -35,
                            ])

                            if score < 5:
                                continue

                            mcap_cr = round(mcap_data[sym_ns]["mcap"] / 1e7)
                            sym     = sym_ns.replace(".NS", "")
                            bottom_rows.append({
                                "Stock":           f"https://www.tradingview.com/chart/?symbol=NSE:{sym}",
                                "Company":         names_map.get(sym, sym),
                                "Price (₹)":      round(price, 2),
                                "% off Peak":      round(pct_off_high, 1),
                                "Bounce from Low": round(bounce_from_low, 1),
                                "RSI":             round(rsi_now, 1),
                                "RSI at Low":      round(rsi_at_low, 1),
                                "RSI Divergence":  round(rsi_div, 1),
                                "Days Since Low":  days_since_low,
                                "Vol Dry-up":      "✅" if vol_dry else "—",
                                "% from 200 EMA":  pct_from_e200,
                                "Score /9":        score,
                                "Mkt Cap (Cr)":    mcap_cr,
                            })
                        except Exception:
                            pass
                except Exception:
                    pass

            prog.empty()
            bottom_rows.sort(key=lambda x: x["Score /9"], reverse=True)
            st.session_state["bottom_data"]    = bottom_rows
            st.session_state["bottom_scanned"] = len(candidates)

        bottom_rows = st.session_state.get("bottom_data", [])
        scanned     = st.session_state.get("bottom_scanned", 0)

        b1, b2, b3, b4 = st.columns(4)
        for col, label, val in [
            (b1, "Stocks Scanned",  f"{scanned:,}"),
            (b2, "Setups Found",    f"{len(bottom_rows)}"),
            (b3, "High Conviction", f"{sum(1 for r in bottom_rows if (r.get('Score /9') or 0) >= 7)} (Score ≥ 7)"),
            (b4, "Vol Dry-up",      f"{sum(1 for r in bottom_rows if r.get('Vol Dry-up') == '✅')} stocks"),
        ]:
            col.markdown(
                f'<div style="background:white;border-left:3px solid #10b981;border-radius:7px;'
                f'padding:6px 12px;box-shadow:0 1px 3px rgba(0,0,0,0.07);margin-bottom:6px;">'
                f'<div style="font-size:0.72rem;color:#64748b;text-transform:uppercase;'
                f'letter-spacing:0.05em;font-weight:600;">{label}</div>'
                f'<div style="font-size:1.0rem;font-weight:700;color:#0f172a;margin-top:2px;">{val}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )

        st.markdown("")

        if bottom_rows:
            df_bot = pd.DataFrame(bottom_rows).head(20).reset_index(drop=True)
            df_bot.index += 1
            st.caption(f"Showing top {len(df_bot)} · sorted by score · {len(bottom_rows)} total (Score ≥ 5)")

            st.dataframe(
                df_bot,
                use_container_width=True,
                height=min(760, 56 + len(df_bot) * 35),
                column_config={
                    "Stock":           st.column_config.LinkColumn("Stock", display_text=r"symbol=NSE:([^&]+)", pinned=True),
                    "Company":         st.column_config.TextColumn("Company"),
                    "Price (₹)":      st.column_config.NumberColumn("Price (₹)",     format="₹%.2f"),
                    "% off Peak":      st.column_config.NumberColumn("% off Peak",    format="%.1f%%"),
                    "Bounce from Low": st.column_config.NumberColumn("Bounce off Low",format="+%.1f%%"),
                    "RSI":             st.column_config.NumberColumn("RSI Now",        format="%.1f"),
                    "RSI at Low":      st.column_config.NumberColumn("RSI at Low",    format="%.1f"),
                    "RSI Divergence":  st.column_config.NumberColumn("RSI Divergence",format="+%.1f"),
                    "Days Since Low":  st.column_config.NumberColumn("Days Since Low",format="%d d"),
                    "Vol Dry-up":      st.column_config.TextColumn("Vol Dry-up"),
                    "% from 200 EMA":  st.column_config.NumberColumn("% from 200 EMA",format="%.1f%%"),
                    "Score /9":        st.column_config.NumberColumn("Score /9",      format="%d ⭐"),
                    "Mkt Cap (Cr)":    st.column_config.NumberColumn("Mkt Cap (Cr)",  format="₹%,d Cr"),
                },
            )

            with st.expander("ℹ️ How Bottom Formation scoring works"):
                st.markdown("""
**Filters applied:**
- Pulled back 20–55% from 52-week high (in a real correction, not minor dip)
- Bounced at least 7% off the 52-week low (base confirmed)
- RSI was oversold (< 42) at the recent low, now recovering (40–65)
- RSI today > RSI at the recent low (bullish divergence — key signal)
- Higher lows: price floor rising over the last 2 weeks

**Score /9 signals:**
| Signal | What it means |
|--------|--------------|
| Vol Dry-up | Recent 15-day avg volume < 85% of prior 30-day avg — sellers leaving |
| RSI Divergence > 15 | RSI recovered meaningfully (like Sun TV: from 32 → 61) |
| Bounce > 15% | Strong initial move off the low |
| Days Since Low ≤ 25 | Fresh bottom — move hasn't started yet |
| Near 200 EMA (−12% to +3%) | Approaching the key trend line from below |
| RSI > 50 | Momentum crossed into bullish territory |
| Clear higher low | Last 5-day low > recent major low by > 3% |
| Volume picking up today | Buyers stepping in |
| Off peak by < 35% | Not too deep — recovery easier |

**Score ≥ 7** = high conviction. **Score 5–6** = worth watching.
""")
        else:
            st.info("No bottom formation setups found right now. Try again after market close.")

# ── TAB 5: CONSOLIDATION ──────────────────────────────────────────────────────
with tab5:
    st.caption(
        "Finds stocks that have been trading in a tight, narrowing range (coiling) for 2–4 weeks "
        "while volume dries up — a Volatility Contraction Pattern (VCP) that typically precedes a "
        "strong breakout. These are already in an uptrend, just pausing before the next leg up."
    )

    if not _nse_market_open() and "consol_data" not in st.session_state:
        _auto_con, _auto_con_dt = _load_history_section("CONSOLIDATION")
        if _auto_con:
            st.session_state["consol_data"] = _auto_con
            st.session_state["consol_requested"] = True
            st.session_state["consol_from_history"] = _auto_con_dt

    if st.button("📦 Scan Consolidation Setups", key="run_consol"):
        st.session_state.pop("consol_data", None)
        st.session_state.pop("consol_from_history", None)
        if not _nse_market_open():
            _auto_con, _auto_con_dt = _load_history_section("CONSOLIDATION")
            if _auto_con:
                st.session_state["consol_data"] = _auto_con
                st.session_state["consol_from_history"] = _auto_con_dt
        st.session_state["consol_requested"] = True

    if st.session_state.get("consol_from_history"):
        st.caption(f"🕐 Market closed — showing 3PM export data from {st.session_state['consol_from_history']}")

    if st.session_state.get("consol_requested"):
        if "consol_data" not in st.session_state:
            import yfinance as yf

            mcap_data = _load_json(_MCAP_CACHE)
            uc_data   = _load_json(_UNIVERSE_CACHE)
            names_map = uc_data.get("names", {})

            candidates = [
                k for k, v in mcap_data.items()
                if isinstance(v, dict) and 5_000_000_000 <= v.get("mcap", 0) < 500_000_000_000
            ]

            if not candidates:
                st.warning("Mcap cache is empty — run the Screener tab first to populate it.")
                st.session_state.pop("consol_requested", None)
                st.stop()

            st.info(f"Scanning **{len(candidates)} stocks** for consolidation setups…")

            # Live prices during market hours for consolidation tab
            _live_con = {}
            if _nse_market_open():
                with st.spinner("Fetching live prices…"):
                    _live_con = _fetch_live_intraday(tuple(candidates))
                st.caption(f"🟢 Live prices active for {len(_live_con)} stocks")
            else:
                st.caption("🕐 Market closed — using last session close")

            BATCH = 200
            batches = [candidates[i:i+BATCH] for i in range(0, len(candidates), BATCH)]
            prog = st.progress(0, text="Downloading price data…")
            consol_rows = []

            for bi, batch in enumerate(batches):
                prog.progress(
                    (bi + 1) / len(batches),
                    text=f"Batch {bi+1}/{len(batches)} — {len(consol_rows)} setups found so far…"
                )
                try:
                    dh = yf.download(batch, period="1y", auto_adjust=True,
                                     progress=False, threads=True)
                    if dh.empty:
                        continue
                    close = dh["Close"] if "Close" in dh else dh
                    try: vol_df  = dh["Volume"]
                    except: vol_df = None
                    try: high_df = dh["High"]
                    except: high_df = None
                    try: low_df  = dh["Low"]
                    except: low_df = None
                    if isinstance(close, pd.Series):
                        close = close.to_frame(name=batch[0])

                    for sym_ns in batch:
                        try:
                            s = close[sym_ns].dropna()
                            if len(s) < 60:
                                continue
                            c = list(s.astype(float))
                            v = list(vol_df[sym_ns].dropna().astype(float))   if vol_df  is not None and sym_ns in vol_df.columns  else []
                            h = list(high_df[sym_ns].dropna().astype(float))  if high_df is not None and sym_ns in high_df.columns else c
                            l = list(low_df[sym_ns].dropna().astype(float))   if low_df  is not None and sym_ns in low_df.columns  else c

                            price = _live_con.get(sym_ns, c[-1])
                            e200  = _ema_val(c, 200) if len(c) >= 200 else None
                            e50   = _ema_val(c, 50)
                            e20   = _ema_val(c, 20)
                            if not e50 or not e20:
                                continue

                            # Price above 50 EMA — in uptrend
                            if price < e50:
                                continue

                            # RSI neutral/bullish — not overbought
                            rsi = _rsi_wilder(c)
                            if not (44 <= rsi <= 66):
                                continue

                            # Tight range over last 20 days (< 10%)
                            if len(h) < 20 or len(l) < 20:
                                continue
                            range_20d = (max(h[-20:]) - min(l[-20:])) / price * 100
                            if range_20d > 10:
                                continue

                            # Range over last 10 days
                            range_10d   = (max(h[-10:]) - min(l[-10:])) / price * 100
                            range_prev10 = (max(h[-20:-10]) - min(l[-20:-10])) / price * 100
                            coiling     = range_10d < range_prev10

                            # Volume drying up during consolidation
                            vol_dry   = False
                            vol_ratio = None
                            if len(v) >= 40:
                                avg_consol = sum(v[-20:]) / 20
                                avg_prior  = sum(v[-40:-20]) / 20
                                if avg_prior > 0:
                                    vol_ratio = round(avg_consol / avg_prior, 2)
                                    vol_dry   = avg_consol < avg_prior * 0.80

                            # Stock was rising before consolidation
                            prior_up = len(c) >= 45 and c[-20] > c[-45]

                            # Not too far from 52-week high
                            high52       = max(h[-252:]) if len(h) >= 252 else max(h)
                            pct_from_high = (price - high52) / high52 * 100
                            if pct_from_high < -25:
                                continue

                            # Price still holding above 20 EMA
                            if price < e20 * 0.97:
                                continue

                            above_200        = e200 and price > e200
                            at_ema_support   = (abs(price / e20 - 1) <= 0.02 or abs(price / e50 - 1) <= 0.02)
                            consecutive_tight = range_10d < 5

                            score = sum([
                                vol_dry,
                                coiling,
                                consecutive_tight,
                                prior_up,
                                bool(above_200),
                                rsi >= 52,
                                at_ema_support,
                                pct_from_high >= -10,
                                len(v) >= 5 and v[-1] < sum(v[-6:-1]) / 5,
                            ])

                            if score < 5:
                                continue

                            pct_from_e200 = round((price - e200) / e200 * 100, 1) if e200 else None
                            mcap_cr       = round(mcap_data[sym_ns]["mcap"] / 1e7)
                            sym           = sym_ns.replace(".NS", "")
                            consol_rows.append({
                                "Stock":          f"https://www.tradingview.com/chart/?symbol=NSE:{sym}",
                                "Company":        names_map.get(sym, sym),
                                "Price (₹)":     round(price, 2),
                                "Range 20D %":    round(range_20d, 1),
                                "Range 10D %":    round(range_10d, 1),
                                "Coiling":        "✅" if coiling else "—",
                                "RSI":            round(rsi, 1),
                                "Vol Dry-up":     "✅" if vol_dry else "—",
                                "Vol Ratio":      vol_ratio,
                                "% from 200 EMA": pct_from_e200,
                                "% from High":    round(pct_from_high, 1),
                                "Score /9":       score,
                                "Mkt Cap (Cr)":   mcap_cr,
                            })
                        except Exception:
                            pass
                except Exception:
                    pass

            prog.empty()
            consol_rows.sort(key=lambda x: x["Score /9"], reverse=True)
            st.session_state["consol_data"]    = consol_rows
            st.session_state["consol_scanned"] = len(candidates)

        consol_rows = st.session_state.get("consol_data", [])
        scanned     = st.session_state.get("consol_scanned", 0)

        c1, c2, c3, c4 = st.columns(4)
        for col, label, val in [
            (c1, "Stocks Scanned",  f"{scanned:,}"),
            (c2, "Setups Found",    f"{len(consol_rows)}"),
            (c3, "High Conviction", f"{sum(1 for r in consol_rows if (r.get('Score /9') or 0) >= 7)} (Score ≥ 7)"),
            (c4, "Vol Dry-up",      f"{sum(1 for r in consol_rows if r.get('Vol Dry-up') == '✅')} stocks"),
        ]:
            col.markdown(
                f'<div style="background:white;border-left:3px solid #10b981;border-radius:7px;'
                f'padding:6px 12px;box-shadow:0 1px 3px rgba(0,0,0,0.07);margin-bottom:6px;">'
                f'<div style="font-size:0.72rem;color:#64748b;text-transform:uppercase;'
                f'letter-spacing:0.05em;font-weight:600;">{label}</div>'
                f'<div style="font-size:1.0rem;font-weight:700;color:#0f172a;margin-top:2px;">{val}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )

        st.markdown("")

        if consol_rows:
            df_con = pd.DataFrame(consol_rows).head(20).reset_index(drop=True)
            df_con.index += 1
            st.caption(f"Showing top {len(df_con)} · sorted by score · {len(consol_rows)} total (Score ≥ 5)")

            st.dataframe(
                df_con,
                use_container_width=True,
                height=min(760, 56 + len(df_con) * 35),
                column_config={
                    "Stock":          st.column_config.LinkColumn("Stock", display_text=r"symbol=NSE:([^&]+)", pinned=True),
                    "Company":        st.column_config.TextColumn("Company"),
                    "Price (₹)":     st.column_config.NumberColumn("Price (₹)",      format="₹%.2f"),
                    "Range 20D %":    st.column_config.NumberColumn("Range 20D",      format="%.1f%%"),
                    "Range 10D %":    st.column_config.NumberColumn("Range 10D",      format="%.1f%%"),
                    "Coiling":        st.column_config.TextColumn("Coiling"),
                    "RSI":            st.column_config.NumberColumn("RSI",            format="%.1f"),
                    "Vol Dry-up":     st.column_config.TextColumn("Vol Dry-up"),
                    "Vol Ratio":      st.column_config.NumberColumn("Vol Ratio (Consol/Prior)", format="%.2fx"),
                    "% from 200 EMA": st.column_config.NumberColumn("% from 200 EMA", format="%.1f%%"),
                    "% from High":    st.column_config.NumberColumn("% from 52W High", format="%.1f%%"),
                    "Score /9":       st.column_config.NumberColumn("Score /9",        format="%d ⭐"),
                    "Mkt Cap (Cr)":   st.column_config.NumberColumn("Mkt Cap (Cr)",    format="₹%,d Cr"),
                },
            )

            with st.expander("ℹ️ How Consolidation scoring works"):
                st.markdown("""
**Filters applied:**
- Price above 50 EMA — confirmed uptrend
- RSI 44–66 — neutral/mild bullish, not overbought
- Price range over last 20 days < 10% — actually consolidating (not trending)
- Within 25% of 52-week high — at highs, not stuck in a downtrend
- Price not below 20 EMA by more than 3% — still in base, not breaking down

**Score /9 signals:**
| Signal | What it means |
|--------|--------------|
| Vol Dry-up | Avg volume last 20d < 80% of prior 20d — sellers gone, base forming |
| Coiling | Last 10-day range is smaller than prior 10-day range — spring tightening |
| Very tight (< 5% range) | Extremely compressed last 10 days — maximum coiling |
| Prior uptrend | Price was rising 20–45 days ago — this is a pause, not a drift |
| Above 200 EMA | Long-term uptrend intact — strong backdrop |
| RSI ≥ 52 | Momentum holding in bullish zone during base |
| At EMA support | Sitting on 20 EMA or 50 EMA — natural launch pad |
| Near 52W high (< 10% off) | Consolidating at highs — strongest possible position |
| Today quiet | Today's volume below 5-day avg — base still being built |

**Score ≥ 7** = high conviction coil. **Score 4–6** = worth watching.
⚠️ For informational purposes only — not financial advice.
""")
        else:
            st.info("No consolidation setups found right now. Try again after market close.")

st.markdown("</div>", unsafe_allow_html=True)

# ── History tab ────────────────────────────────────────────────────────────────
def _parse_history_sections(xl, sheet):
    """Parse a combined history sheet into 3 section DataFrames.
    Handles two formats:
      - Combined (daily_run.py): section title row → header row → data rows, repeated 3×
      - Simple (app.py save): header row directly at row 0 → data rows (Upside Setup only)
    """
    raw = xl.parse(sheet, header=None, dtype=str).fillna("")
    sections = {}
    i = 0
    found_any_section = False

    while i < len(raw):
        cell0 = str(raw.iloc[i, 0]).strip()
        # Detect section title rows (combined format from daily_run.py)
        for key, keyword in [("Upside Setup", "UPSIDE"), ("Bottom Formation", "BOTTOM"), ("Consolidation", "CONSOLIDATION")]:
            if keyword in cell0.upper():
                found_any_section = True
                if i + 1 < len(raw):
                    headers = [str(v).strip() for v in raw.iloc[i + 1]]
                    data_rows = []
                    j = i + 2
                    while j < len(raw):
                        row_vals = [str(v).strip() for v in raw.iloc[j]]
                        if all(v == "" or v == "nan" for v in row_vals):
                            break
                        data_rows.append(row_vals)
                        j += 1
                    if data_rows:
                        df = pd.DataFrame(data_rows, columns=headers[:len(data_rows[0])])
                        if "Stock" in df.columns:
                            df = df[df["Stock"].str.strip().str.len() > 0]
                            df = df[df["Stock"] != "Stock"]
                        sections[key] = df.reset_index(drop=True)
                break
        i += 1

    # Fallback: simple format — row 0 is header, no section titles
    if not found_any_section:
        headers = [str(v).strip() for v in raw.iloc[0]]
        if "Stock" in headers:
            data_rows = [list(raw.iloc[r]) for r in range(1, len(raw))]
            df = pd.DataFrame(data_rows, columns=headers[:len(data_rows[0]) if data_rows else len(headers)])
            df = df[df["Stock"].str.strip().str.len() > 0]
            df = df[df["Stock"] != "Stock"]
            sections["Upside Setup"] = df.reset_index(drop=True)

    return sections


def _history_tab():
    hist_path = _os.path.join(_DIR, "history.xlsx")
    if not _os.path.exists(hist_path):
        st.info("No history yet — run the Upside Setup screener first.")
        return

    xl = pd.ExcelFile(hist_path)
    date_sheets = sorted(xl.sheet_names)
    last10 = list(reversed(date_sheets[-10:]))   # newest first

    # Parse all sections for all dates
    all_sections = {}
    for sheet in last10:
        try:
            all_sections[sheet] = _parse_history_sections(xl, sheet)
        except Exception:
            all_sections[sheet] = {}

    section_names = ["Upside Setup", "Bottom Formation", "Consolidation"]
    htab1, htab2, htab3 = st.tabs(["🚀 Upside Setup", "🔍 Bottom Formation", "📦 Consolidation"])

    for htab, sec_name in zip([htab1, htab2, htab3], section_names):
        with htab:
            # Build pivot: rows=Rank, columns=dates
            max_rank = max(
                (len(all_sections[d].get(sec_name, pd.DataFrame())) for d in last10),
                default=0
            )
            if max_rank == 0:
                st.info(f"No {sec_name} history data yet.")
                continue

            rows = []
            green_cells = {}  # (rank, date_key) -> bool
            _TICK_COLS_H = ["Prior Uptrend", "3D Squeeze", "Net Accum", "Rising Lows", "Entry Trigger"]
            for rank in range(1, max_rank + 1):
                row = {"Rank": rank}
                for date in last10:
                    df = all_sections[date].get(sec_name, pd.DataFrame())
                    date_key = date[:10]
                    is_green = False
                    if not df.empty and rank - 1 < len(df):
                        r = df.iloc[rank - 1]
                        ticker = str(r.get("Stock", "")).strip()
                        score_col = next((c for c in ["Score /10", "Score /9"] if c in df.columns), None)
                        score  = str(r.get(score_col, "")).strip() if score_col else ""
                        row[date_key] = f"{ticker}  ·  {score}" if score else ticker
                        _present = [c for c in _TICK_COLS_H if c in df.columns]
                        is_green = bool(_present) and all(str(r.get(c, "")) in ("✅", "Yes") for c in _present)
                    else:
                        row[date_key] = "—"
                    green_cells[(rank, date_key)] = is_green
                rows.append(row)

            pivot = pd.DataFrame(rows).set_index("Rank")
            st.caption(f"Top picks across the last {len(last10)} sessions · newest left. Click a date below to see full details.")

            # Render as HTML so stock names are clickable TradingView links
            _th_s = ("padding:5px 10px;font-size:12px;font-weight:600;text-align:left;"
                     "border-bottom:2px solid #e5e7eb;background:#f9fafb;color:#374151;"
                     "white-space:nowrap;position:sticky;top:0;z-index:1;")
            _td_b2 = "padding:4px 10px;font-size:12px;border-bottom:1px solid #f3f4f6;white-space:nowrap;"
            _ph = f'<th style="{_th_s}width:40px;">Rank</th>'
            for _pc in pivot.columns:
                _ph += f'<th style="{_th_s}">{_pc}</th>'
            _pb = ""
            for _pi, _prow in pivot.iterrows():
                _row_bg2 = "#ffffff" if (_pi - 1) % 2 == 0 else "#f9fafb"
                _pcells = f'<td style="{_td_b2}color:#9ca3af;text-align:right;background:{_row_bg2};">{_pi}</td>'
                for _pcol in pivot.columns:
                    _pv = str(_prow[_pcol]) if pd.notna(_prow[_pcol]) else "—"
                    _is_perfect = green_cells.get((_pi, _pcol), False)
                    if _pv and _pv != "—":
                        _parts = _pv.split("·")
                        _ticker = _parts[0].strip()
                        _sc = f" · {_parts[1].strip()}" if len(_parts) > 1 else ""
                        _tv = f"https://www.tradingview.com/chart/?symbol=NSE:{_ticker}"
                        if _is_perfect:
                            _cs2 = f"{_td_b2}background:#dcfce7;"
                            _pinner = (f'<a href="{_tv}" target="_blank" '
                                       f'style="color:#166534;text-decoration:none;font-weight:700;">'
                                       f'{_ticker}</a>'
                                       f'<span style="color:#166534;font-size:11px;">{_sc}</span>')
                        else:
                            _cs2 = f"{_td_b2}background:{_row_bg2};color:#374151;"
                            _pinner = (f'<a href="{_tv}" target="_blank" '
                                       f'style="color:#2563eb;text-decoration:none;font-weight:500;">'
                                       f'{_ticker}</a>'
                                       f'<span style="color:#9ca3af;font-size:11px;">{_sc}</span>')
                    else:
                        _cs2 = f"{_td_b2}background:{_row_bg2};"
                        _pinner = '<span style="color:#d1d5db;">—</span>'
                    _pcells += f'<td style="{_cs2}">{_pinner}</td>'
                _pb += f'<tr>{_pcells}</tr>'
            st.markdown(
                f'<div style="overflow-x:auto;overflow-y:auto;max-height:520px;'
                f'border-radius:8px;border:1px solid #e5e7eb;">'
                f'<table style="width:100%;border-collapse:collapse;">'
                f'<thead><tr>{_ph}</tr></thead><tbody>{_pb}</tbody>'
                f'</table></div>',
                unsafe_allow_html=True
            )

            st.markdown("---")
            selected = st.selectbox("Full details for date", last10, index=0, key=f"hist_sel_{sec_name}")
            df_detail = all_sections.get(selected, {}).get(sec_name, pd.DataFrame())
            if not df_detail.empty:
                show_cols = [c for c in df_detail.columns if c.lower() not in ("chart", "")]
                df_out = df_detail[show_cols].copy().reset_index(drop=True)
                df_out.index += 1
                df_out.index.name = "Rank"
                _det_col_cfg = {}
                if "Stock" in df_out.columns:
                    df_out["Stock"] = df_out["Stock"].apply(
                        lambda s: f"https://www.tradingview.com/chart/?symbol=NSE:{s}" if s else s
                    )
                    _det_col_cfg["Stock"] = st.column_config.LinkColumn(
                        "Stock", display_text=r"symbol=NSE:([^&]+)", pinned=True
                    )
                _TICK_COLS_DET = ["Prior Uptrend", "3D Squeeze", "Net Accum", "Rising Lows", "Entry Trigger"]
                def _hl_det_row(row, _tc=_TICK_COLS_DET):
                    _pr = [c for c in _tc if c in row.index]
                    if _pr and all(str(row.get(c, "")) in ("✅", "Yes") for c in _pr):
                        return ["background-color:#dcfce7;color:#166534;font-weight:700"] * len(row)
                    return [""] * len(row)
                st.dataframe(
                    df_out.style.apply(_hl_det_row, axis=1),
                    column_config=_det_col_cfg, use_container_width=True, height=560
                )
            else:
                st.info("No data for this date.")


with tab6:
    _history_tab()

st.markdown("</div>", unsafe_allow_html=True)
