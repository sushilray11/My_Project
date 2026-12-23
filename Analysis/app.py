import streamlit as st
import pandas as pd

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="NSE F&O Analysis",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS — Dashboard Theme ───────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

/* ── Base ── */
html, body, [data-testid="stAppViewContainer"], .main {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
}
.main { background: #f1f5f9 !important; }
.main .block-container {
    padding-top: 0 !important;
    padding-left: 0 !important;
    padding-right: 0 !important;
    padding-bottom: 0 !important;
    max-width: 100% !important;
}

/* ── Remove Streamlit top header bar ── */
[data-testid="stHeader"] { display: none !important; height: 0 !important; }
[data-testid="stToolbar"] { display: none !important; }
[data-testid="stDecoration"] { display: none !important; }
header { display: none !important; height: 0 !important; }
:root { --header-height: 0rem !important; }

/* ── Kill all top padding/margin on every container layer ── */
section.main > div { padding-top: 0 !important; margin-top: 0 !important; }
.appview-container .main .block-container { padding-top: 0 !important; }
[data-testid="stMainBlockContainer"] { padding-top: 0 !important; }
div.block-container { padding-top: 0 !important; margin-top: 0 !important; }
.stApp > div:first-child { padding-top: 0 !important; margin-top: 0 !important; }

/* ── Pull navbar flush to top ── */
.top-navbar { margin-top: -2rem !important; }

/* ── Tighten vertical spacing between elements ── */
[data-testid="stVerticalBlock"] > [data-testid="stVerticalBlockBorderWrapper"],
[data-testid="stVerticalBlock"] > div { gap: 0 !important; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #0f172a !important;
    border-right: 1px solid #1e293b !important;
}
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] small,
[data-testid="stSidebar"] .stCaption { color: #94a3b8 !important; }
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 { color: #f1f5f9 !important; }
[data-testid="stSidebar"] input {
    background: #1e293b !important;
    border: 1px solid #334155 !important;
    color: #f1f5f9 !important;
    border-radius: 6px !important;
}
[data-testid="stSidebar"] details summary,
[data-testid="stSidebar"] details p { color: #94a3b8 !important; }

/* ── Top navbar ── */
.top-navbar {
    background: linear-gradient(135deg, #0f172a 0%, #1e3a5f 100%);
    padding: 1.1rem 2.2rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 0;
}
.nav-title {
    font-size: 1.45rem;
    font-weight: 700;
    color: #f8fafc;
    letter-spacing: -0.02em;
    margin: 0;
}
.nav-subtitle {
    font-size: 0.78rem;
    color: #94a3b8;
    margin-top: 3px;
}
.nav-badge {
    background: #1d4ed8;
    color: #bfdbfe;
    padding: 5px 14px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.03em;
}

/* ── Content wrapper ── */
.content-wrap { padding: 0.6rem 2rem; }

/* ── Stat cards ── */
div[data-testid="metric-container"] {
    background: white;
    border-radius: 10px;
    padding: 1rem 1.2rem !important;
    box-shadow: 0 1px 3px rgba(0,0,0,0.08);
    border-left: 4px solid #3b82f6;
}
div[data-testid="metric-container"] label { color: #64748b !important; font-size: 0.72rem !important; text-transform: uppercase; letter-spacing: 0.05em; font-weight: 500 !important; }
div[data-testid="metric-container"] [data-testid="stMetricValue"] { color: #0f172a !important; font-size: 1.4rem !important; font-weight: 700 !important; }

/* ── Section headers ── */
.section-header {
    background: #0f172a;
    padding: 0.85rem 1.4rem;
    border-radius: 10px 10px 0 0;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-top: 0.5rem;
}
.section-header-title {
    color: #f8fafc;
    font-size: 0.95rem;
    font-weight: 600;
    margin: 0;
    letter-spacing: -0.01em;
}
.section-badge {
    background: #1d4ed8;
    color: #bfdbfe;
    font-size: 0.7rem;
    padding: 3px 10px;
    border-radius: 12px;
    font-weight: 500;
}
.section-body {
    background: white;
    border-radius: 0 0 10px 10px;
    padding: 1.2rem 1.4rem;
    box-shadow: 0 1px 3px rgba(0,0,0,0.08);
    margin-bottom: 1.5rem;
}

/* ── Tables ── */
div[data-testid="stDataFrame"] {
    border-radius: 8px !important;
    overflow: hidden !important;
    border: 1px solid #e2e8f0 !important;
}

/* ── Buttons ── */
.stButton > button {
    background: #1d4ed8 !important;
    color: white !important;
    border: none !important;
    border-radius: 7px !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 500 !important;
    font-size: 0.85rem !important;
    padding: 0.45rem 1.2rem !important;
    transition: background 0.2s !important;
}
.stButton > button:hover { background: #1e40af !important; }

/* ── Inputs ── */
.stTextInput input {
    border-radius: 7px !important;
    border: 1.5px solid #e2e8f0 !important;
    background: #f8fafc !important;
    font-size: 0.87rem !important;
    font-family: 'Inter', sans-serif !important;
}
.stTextInput input:focus {
    border-color: #3b82f6 !important;
    box-shadow: 0 0 0 3px rgba(59,130,246,0.15) !important;
    background: white !important;
}

/* ── Info / warning boxes ── */
div[data-testid="stInfo"] {
    background: #eff6ff !important;
    border: 1px solid #bfdbfe !important;
    border-radius: 8px !important;
    color: #1e40af !important;
}
div[data-testid="stWarning"] {
    border-radius: 8px !important;
}

/* ── Caption ── */
.stCaption p { color: #64748b !important; font-size: 0.77rem !important; }

/* ── Progress bar ── */
div[data-testid="stProgressBar"] > div { background: #3b82f6 !important; }

/* ── Divider ── */
hr { border-color: #e2e8f0 !important; margin: 1.2rem 0 !important; }

/* ── Tabs — Enhanced styling ── */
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
    color: #1d4ed8 !important;
    border-bottom: 3px solid #1d4ed8 !important;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05) !important;
}

/* ── Tab content wrapper ── */
[data-testid="stTabs"] {
    border-top: 1px solid #e2e8f0 !important;
    padding-top: 1.2rem !important;
}

/* ── Tab panels ── */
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
        <div style="font-size:1.1rem;font-weight:700;color:#f8fafc;letter-spacing:-0.02em;">📊 F&amp;O Analysis</div>
        <div style="font-size:0.72rem;color:#64748b;margin-top:3px;">NSE Derivatives Screener</div>
    </div>
    """, unsafe_allow_html=True)

# ── Top Navbar ─────────────────────────────────────────────────────────────────
@st.cache_data(ttl=300, show_spinner=False)
def _fetch_indices():
    import yfinance as yf
    out = {}
    for key, sym in [("nifty", "^NSEI"), ("sensex", "^BSESN")]:
        try:
            fi = yf.Ticker(sym).fast_info
            price = fi.last_price
            prev  = fi.previous_close
            chg   = (price - prev) / prev * 100 if prev else 0
            out[key] = (price, chg)
        except Exception:
            out[key] = (None, 0)
    return out

_indices = _fetch_indices()

def _idx_html(label, price, chg):
    if price is None:
        return f'<div style="text-align:right"><div style="font-size:10px;color:#94a3b8">{label}</div><div style="font-size:12px;color:#64748b">—</div></div>'
    color = "#4ade80" if chg >= 0 else "#f87171"
    arrow = "▲" if chg >= 0 else "▼"
    sign  = "+" if chg >= 0 else ""
    return (
        f'<div style="text-align:right;margin-left:24px">'
        f'  <div style="font-size:10px;color:#94a3b8;letter-spacing:.6px;font-weight:500">{label}</div>'
        f'  <div style="font-size:16px;font-weight:700;color:#f8fafc;line-height:1.3">{price:,.2f}'
        f'    <span style="font-size:12px;font-weight:600;color:{color};margin-left:5px">{arrow} {sign}{chg:.2f}%</span>'
        f'  </div>'
        f'</div>'
    )

_nifty_html  = _idx_html("NIFTY 50",  *_indices["nifty"])
_sensex_html = _idx_html("SENSEX",    *_indices["sensex"])

st.markdown(f"""
<div class="top-navbar">
    <div>
        <div class="nav-title">📊 NSE F&amp;O Analysis</div>
        <div class="nav-subtitle">Futures &amp; Options Screener — <span style="font-size:0.72rem;opacity:0.7;">powered by yfinance</span></div>
    </div>
    <div style="display:flex;align-items:center;gap:4px">
        <a href="https://chartink.com/dashboard/439817" target="_blank"
           style="display:inline-block;margin-right:16px;padding:5px 13px;
                  background:#1e40af;color:#e0f2fe;font-size:12px;font-weight:600;
                  border-radius:6px;text-decoration:none;letter-spacing:.3px;
                  border:1px solid #3b82f6;">📈 Chartink</a>
        {_nifty_html}
        {_sensex_html}
        <span class="nav-badge" style="margin-left:16px">F&amp;O Live</span>
    </div>
</div>
<div class="content-wrap" style="padding-bottom:0">
""", unsafe_allow_html=True)

# ── Company name lookup: NSE symbol → display name ───────────────────────────
_COMPANY_NAMES = {
    "ABB":"ABB India","POWERINDIA":"Hitachi Energy India","ADANIENT":"Adani Enterprises",
    "ADANIGREEN":"Adani Green Energy","ADANIPORTS":"Adani Ports & SEZ","ADANIPOWER":"Adani Power",
    "ADANIENSOL":"Adani Energy Solutions","ABCAPITAL":"Aditya Birla Capital","ALKEM":"Alkem Laboratories",
    "GVT&D":"GE Vernova T&D India","AMBUJACEM":"Ambuja Cements","AMBER":"Amber Enterprises India",
    "ANGELONE":"Angel One","APLAPOLLO":"APL Apollo Tubes","APOLLOHOSP":"Apollo Hospitals",
    "ASHOKLEY":"Ashok Leyland","ASIANPAINT":"Asian Paints","ASTRAL":"Astral",
    "AUROPHARMA":"Aurobindo Pharma","AUBANK":"AU Small Finance Bank","DMART":"Avenue Supermarts (D-Mart)",
    "AXISBANK":"Axis Bank","BAJAJ-AUTO":"Bajaj Auto","BAJAJFINSV":"Bajaj Finserv",
    "BAJFINANCE":"Bajaj Finance","BANDHANBNK":"Bandhan Bank",
    "BANKBARODA":"Bank of Baroda","BANKINDIA":"Bank of India","BHARTIARTL":"Bharti Airtel",
    "BDL":"Bharat Dynamics","BEL":"Bharat Electronics","BHARATFORG":"Bharat Forge",
    "INDUSTOWER":"Indus Towers","BPCL":"BPCL","BHEL":"BHEL","BIOCON":"Biocon",
    "BLUESTARCO":"Blue Star","BOSCHLTD":"Bosch India","BRITANNIA":"Britannia Industries",
    "BSE":"BSE","ZYDUSLIFE":"Zydus Lifesciences","CANBK":"Canara Bank","CDSL":"CDSL",
    "CHOLAFIN":"Cholamandalam Investment & Finance","CIPLA":"Cipla","COALINDIA":"Coal India",
    "COCHINSHIP":"Cochin Shipyard","COLPAL":"Colgate-Palmolive India","CAMS":"CAMS",
    "CONCOR":"Container Corp of India","CROMPTON":"Crompton Greaves Consumer","CGPOWER":"CG Power",
    "CUMMINSIND":"Cummins India","DABUR":"Dabur India","DELHIVERY":"Delhivery",
    "DIVISLAB":"Divi's Laboratories","DIXON":"Dixon Technologies","DLF":"DLF",
    "DRREDDY":"Dr. Reddy's Laboratories","EICHERMOT":"Eicher Motors","FEDERALBNK":"Federal Bank",
    "FORTIS":"Fortis Healthcare","FORCEMOT":"Force Motors","NYKAA":"Nykaa (FSN E-Commerce)",
    "GAIL":"GAIL India","GLENMARK":"Glenmark Pharmaceuticals","GMRAIRPORT":"GMR Airports",
    "GODREJCP":"Godrej Consumer Products","GODFRYPHLP":"Godfrey Phillips India",
    "GODREJPROP":"Godrej Properties","GRASIM":"Grasim Industries","HAVELLS":"Havells India",
    "HCLTECH":"HCL Technologies","HDFCAMC":"HDFC AMC","HDFCBANK":"HDFC Bank",
    "HDFCLIFE":"HDFC Life Insurance","HEROMOTOCO":"Hero MotoCorp","HAL":"Hindustan Aeronautics (HAL)",
    "HINDALCO":"Hindalco Industries","HINDUNILVR":"Hindustan Unilever","HINDPETRO":"HPCL",
    "HINDZINC":"Hindustan Zinc","HYUNDAI":"Hyundai Motor India","ICICIBANK":"ICICI Bank",
    "ICICIGI":"ICICI Lombard GI","IDEA":"Vodafone Idea",
    "IDFCFIRSTB":"IDFC First Bank","360ONE":"360 ONE WAM","INDUSINDBK":"IndusInd Bank",
    "IEX":"Indian Energy Exchange","INDHOTEL":"Indian Hotels (Taj)","INDIANB":"Indian Bank",
    "IOC":"Indian Oil Corp","IRFC":"IRFC","IREDA":"IREDA","NAUKRI":"Info Edge (Naukri)",
    "INFY":"Infosys","INOXWIND":"INOX Wind","INDIGO":"IndiGo (InterGlobe Aviation)","ITC":"ITC",
    "JINDALSTEL":"Jindal Steel & Power","JIOFIN":"Jio Financial Services","JSWENERGY":"JSW Energy",
    "JSWSTEEL":"JSW Steel","JUBLFOOD":"Jubilant FoodWorks","KALYANKJIL":"Kalyan Jewellers",
    "KAYNES":"Kaynes Technology","KEI":"KEI Industries","KFINTECH":"KFin Technologies",
    "KOTAKBANK":"Kotak Mahindra Bank","KPITTECH":"KPIT Technologies","LT":"Larsen & Toubro",
    "LAURUSLABS":"Laurus Labs","LICI":"LIC India","LICHSGFIN":"LIC Housing Finance",
    "LTF":"L&T Finance","LTM":"LTIMindtree","LUPIN":"Lupin","LODHA":"Lodha Developers",
    "M&M":"Mahindra & Mahindra","MANAPPURAM":"Manappuram Finance","MANKIND":"Mankind Pharma",
    "MARICO":"Marico","MARUTI":"Maruti Suzuki","MFSL":"Max Financial Services",
    "MAXHEALTH":"Max Healthcare","MAZDOCK":"Mazagon Dock Shipbuilders","MCX":"MCX",
    "UNOMINDA":"UNO Minda","MOTILALOFS":"Motilal Oswal Financial Services",
    "MOTHERSON":"Motherson Sumi Systems","MPHASIS":"Mphasis","MUTHOOTFIN":"Muthoot Finance",
    "NATIONALUM":"National Aluminium","NMDC":"NMDC","NBCC":"NBCC India",
    "NESTLEIND":"Nestlé India","NHPC":"NHPC","COFORGE":"Coforge","NTPC":"NTPC",
    "OBEROIRLTY":"Oberoi Realty","OIL":"Oil India",
    "PAYTM":"Paytm (One 97 Communications)","ONGC":"ONGC","OFSS":"Oracle Financial Services",
    "PAGEIND":"Page Industries","POLICYBZR":"PB Fintech (Policybazaar)",
    "PERSISTENT":"Persistent Systems","PETRONET":"Petronet LNG","PGEL":"PG Electroplast",
    "PHOENIXLTD":"Phoenix Mills","PIDILITIND":"Pidilite Industries","PIIND":"PI Industries",
    "PNBHOUSING":"PNB Housing Finance","POLYCAB":"Polycab India","PFC":"Power Finance Corp (PFC)",
    "POWERGRID":"Power Grid Corp","PREMIERENE":"Premier Energies","PRESTIGE":"Prestige Estates Projects",
    "PNB":"Punjab National Bank","RADICO":"Radico Khaitan","RVNL":"Rail Vikas Nigam (RVNL)",
    "RBLBANK":"RBL Bank","RELIANCE":"Reliance Industries","NAM-INDIA":"Nippon India AMC",
    "PATANJALI":"Patanjali Foods","RECLTD":"REC","SAIL":"Steel Authority of India (SAIL)",
    "SBICARD":"SBI Cards","SBILIFE":"SBI Life Insurance","SHREECEM":"Shree Cement",
    "SHRIRAMFIN":"Shriram Finance","SIEMENS":"Siemens India","SOLARINDS":"Solar Industries India",
    "SONACOMS":"Sona BLW Precision Forgings","SRF":"SRF","SBIN":"State Bank of India",
    "SUNPHARMA":"Sun Pharma","SUPREMEIND":"Supreme Industries","SUZLON":"Suzlon Energy",
    "SWIGGY":"Swiggy","TATAELXSI":"Tata Elxsi","TATACONSUM":"Tata Consumer Products",
    "TATAPOWER":"Tata Power","TATASTEEL":"Tata Steel",
    "TCS":"Tata Consultancy Services","TECHM":"Tech Mahindra","TITAN":"Titan Company",
    "TORNTPHARM":"Torrent Pharmaceuticals","TRENT":"Trent","TIINDIA":"Tube Investments of India",
    "TVSMOTOR":"TVS Motor","ULTRACEMCO":"UltraTech Cement","UNIONBANK":"Union Bank of India",
    "UPL":"UPL","UNITDSPR":"United Spirits","VBL":"Varun Beverages","VEDL":"Vedanta",
    "VMM":"Vishal Mega Mart","VOLTAS":"Voltas","WAAREEENER":"Waaree Energies","WIPRO":"Wipro",
    "YESBANK":"Yes Bank","ETERNAL":"Eternal (Zomato)",
    "ATHERENERG":"Ather Energy","MAHABANK":"Bank of Maharashtra","SAGILITY":"Sagility India",
    "ANANDRATHI":"Anand Rathi Wealth","ENRIN":"Siemens Energy India",
    "ICICILIFE":"ICICI Life Insurance","UJJIVANSFB":"Ujjivan Small Finance Bank",
    "COROMANDEL":"Coromandel International","CUB":"City Union Bank",
    "DATAPATTNS":"Data Patterns India","KARURVYSYA":"Karur Vysya Bank",
    "NAVINFLUOR":"Navin Fluorine International","SYRMA":"Syrma SGS Technology",
}

# NSE index symbols to exclude from F&O stock list
_FNO_EXCLUDE = {
    "NIFTY","BANKNIFTY","FINNIFTY","MIDCPNIFTY","NIFTYNXT50",
    "NIFTYIT","UNDERLYING","SENSEX","BANKEX","NIFTY50","NIFTY100",
    "NIFTYFPI","TMPV",
}

import json as _json, os as _os, datetime as _dt

def _write_formatted_excel(path, sheets):
    from openpyxl import Workbook
    from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
    HDR_FILL = PatternFill("solid", fgColor="1D4ED8")
    HDR_FONT = Font(color="FFFFFF", bold=True, size=10)
    ALT_FILL = PatternFill("solid", fgColor="EFF6FF")
    POS_FILL = PatternFill("solid", fgColor="DCFCE7")
    NEG_FILL = PatternFill("solid", fgColor="FEE2E2")
    SCR_HI   = PatternFill("solid", fgColor="D1FAE5")
    SCR_MED  = PatternFill("solid", fgColor="FEF9C3")
    THIN     = Side(style="thin", color="E2E8F0")
    BORDER   = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
    CENTER   = Alignment(horizontal="center", vertical="center")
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
        for ri, (_, row) in enumerate(df.iterrows(), 2):
            for ci, col in enumerate(cols, 1):
                val = row[col]
                c = ws.cell(row=ri, column=ci, value=val)
                c.border = BORDER; c.alignment = CENTER
                if ri % 2 == 0:
                    c.fill = ALT_FILL
                if "%" in str(col) and col not in ("Score /10",):
                    try:
                        fv = float(val)
                        c.fill = POS_FILL if fv > 0 else NEG_FILL
                    except (TypeError, ValueError):
                        pass
                if col in ("Score /10", "Score"):
                    try:
                        sv = float(val)
                        c.fill = SCR_HI if sv >= 8 else SCR_MED
                        c.font = Font(bold=True, size=10)
                    except (TypeError, ValueError):
                        pass
        for ci in range(1, len(cols) + 1):
            ml = max((len(str(ws.cell(r, ci).value or "")) for r in range(1, ws.max_row + 1)), default=8)
            ws.column_dimensions[get_column_letter(ci)].width = min(ml + 3, 28)
    wb.save(path)
_CACHE_FILE = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "fno_cache.json")

def _load_fno_cache():
    try:
        with open(_CACHE_FILE, encoding="utf-8") as f:
            c = _json.load(f)
        syms  = c.get("symbols", [])
        names = c.get("names", {})
        age   = (_dt.date.today() - _dt.date.fromisoformat(c.get("updated", "2000-01-01"))).days
        if len(syms) >= 50:
            return syms, names, age
    except Exception:
        pass
    return None, {}, None

def _save_fno_cache(symbols, names):
    try:
        with open(_CACHE_FILE, "w", encoding="utf-8") as f:
            _json.dump({"updated": str(_dt.date.today()), "symbols": symbols, "names": names}, f)
    except Exception:
        pass

@st.cache_data(ttl=86400, show_spinner=False)
def _fetch_fno_symbols():
    """
    Fetch live F&O symbol list (Zerodha) + company names (NSE equity master) weekly.
    Saves both to fno_cache.json. Falls back to cache, then hardcoded list.
    """
    cached_syms, cached_names, cache_age = _load_fno_cache()

    if cached_syms is None or cache_age >= 7:
        try:
            import requests, io
            # Step 1: F&O symbols from Zerodha
            r = requests.get("https://api.kite.trade/instruments", timeout=20)
            r.raise_for_status()
            df = pd.read_csv(io.StringIO(r.text))
            fno = df[(df["exchange"] == "NFO") & (df["instrument_type"] == "FUT")]
            syms = sorted({
                str(s).strip() for s in fno["name"].dropna().unique()
                if str(s).strip() not in _FNO_EXCLUDE
            })
            if len(syms) >= 50:
                # Step 2: Company names from NSE equity master (for new stocks not in hardcoded dict)
                names = dict(cached_names)
                try:
                    r2 = requests.get(
                        "https://archives.nseindia.com/content/equities/EQUITY_L.csv",
                        timeout=20,
                    )
                    r2.raise_for_status()
                    eq = pd.read_csv(io.StringIO(r2.text))
                    sym_col  = eq.columns[0]
                    name_col = next((c for c in eq.columns if "NAME" in c.upper()), None)
                    if name_col:
                        for _, row in eq.iterrows():
                            s = str(row[sym_col]).strip()
                            n = str(row[name_col]).strip()
                            if s in syms and n and n.lower() != "nan":
                                names[s] = n.title()
                except Exception:
                    pass
                _save_fno_cache(syms, names)
                return syms, names, "Zerodha Live"
        except Exception:
            pass
        if cached_syms:
            return cached_syms, cached_names, f"Cache ({cache_age}d old)"
        return None, {}, "Bundled"

    return cached_syms, cached_names, "Zerodha Live"

_fno_live, _fno_cached_names, _fno_source = _fetch_fno_symbols()
# Hardcoded names take priority (cleaner); cached NSE names fill in new/unknown stocks
_COMPANY_NAMES_MERGED = {**_fno_cached_names, **_COMPANY_NAMES}
_FNO = (
    [(s, s, _COMPANY_NAMES_MERGED.get(s, s)) for s in _fno_live]
    if _fno_live
    else [(s, s, _COMPANY_NAMES.get(s, s)) for s in sorted(_COMPANY_NAMES)]
)

_SECTOR = {
    # Financial Services
    "ABCAPITAL":"Financial Services","AXISBANK":"Financial Services",
    "BAJAJFINSV":"Financial Services","BAJFINANCE":"Financial Services",
    "BANDHANBNK":"Financial Services",
    "BANKBARODA":"Financial Services","BANKINDIA":"Financial Services",
    "BSE":"Financial Services","CAMS":"Financial Services",
    "CANBK":"Financial Services","CDSL":"Financial Services",
    "CHOLAFIN":"Financial Services","HDFCAMC":"Financial Services",
    "HDFCBANK":"Financial Services","HDFCLIFE":"Financial Services",
    "ICICIBANK":"Financial Services","ICICIGI":"Financial Services",
    "IDFCFIRSTB":"Financial Services",
    "IEX":"Financial Services","INDUSINDBK":"Financial Services",
    "INDIANB":"Financial Services","IRFC":"Financial Services",
    "JIOFIN":"Financial Services","KFINTECH":"Financial Services",
    "KOTAKBANK":"Financial Services","LICHSGFIN":"Financial Services",
    "LICI":"Financial Services","LTF":"Financial Services",
    "MANAPPURAM":"Financial Services","MFSL":"Financial Services",
    "MOTILALOFS":"Financial Services","MUTHOOTFIN":"Financial Services",
    "NAM-INDIA":"Financial Services","PFC":"Financial Services",
    "POLICYBZR":"Financial Services","PNB":"Financial Services",
    "PNBHOUSING":"Financial Services","RBLBANK":"Financial Services",
    "RECLTD":"Financial Services","SBICARD":"Financial Services",
    "SBILIFE":"Financial Services","SHRIRAMFIN":"Financial Services",
    "SBIN":"Financial Services","UNIONBANK":"Financial Services",
    "YESBANK":"Financial Services","360ONE":"Financial Services",
    "ANGELONE":"Financial Services","AUBANK":"Financial Services",
    "FEDERALBNK":"Financial Services","MCX":"Financial Services",
    "ANANDRATHI":"Financial Services","ICICILIFE":"Financial Services",
    "UJJIVANSFB":"Financial Services","CUB":"Financial Services",
    "KARURVYSYA":"Financial Services",
    # Information Technology
    "HCLTECH":"IT","INFY":"IT","KPITTECH":"IT","LTM":"IT",
    "MPHASIS":"IT","OFSS":"IT","PERSISTENT":"IT","TECHM":"IT",
    "TCS":"IT","WIPRO":"IT","COFORGE":"IT","TATAELXSI":"IT","NAUKRI":"IT",
    # Pharma
    "ALKEM":"Pharma","AUROPHARMA":"Pharma","BIOCON":"Pharma",
    "CIPLA":"Pharma","DIVISLAB":"Pharma","DRREDDY":"Pharma",
    "GLENMARK":"Pharma","LAURUSLABS":"Pharma","LUPIN":"Pharma",
    "MANKIND":"Pharma","SUNPHARMA":"Pharma","TORNTPHARM":"Pharma",
    "ZYDUSLIFE":"Pharma",
    # Automobile
    "ASHOKLEY":"Automobile","BAJAJ-AUTO":"Automobile","EICHERMOT":"Automobile",
    "FORCEMOT":"Automobile","HEROMOTOCO":"Automobile","M&M":"Automobile",
    "MARUTI":"Automobile","TVSMOTOR":"Automobile",
    "UNOMINDA":"Automobile","MOTHERSON":"Automobile","HYUNDAI":"Automobile",
    # Capital Goods
    "ABB":"Capital Goods","BDL":"Capital Goods","BEL":"Capital Goods",
    "BHARATFORG":"Capital Goods","BLUESTARCO":"Capital Goods",
    "BOSCHLTD":"Capital Goods","CGPOWER":"Capital Goods",
    "CUMMINSIND":"Capital Goods","DIXON":"Capital Goods","HAL":"Capital Goods",
    "HAVELLS":"Capital Goods","KEI":"Capital Goods","POLYCAB":"Capital Goods",
    "SIEMENS":"Capital Goods","TIINDIA":"Capital Goods","VOLTAS":"Capital Goods",
    "KAYNES":"Capital Goods","PGEL":"Capital Goods","SONACOMS":"Capital Goods",
    "GVT&D":"Capital Goods","POWERINDIA":"Capital Goods","AMBER":"Capital Goods",
    "APLAPOLLO":"Capital Goods","SOLARINDS":"Capital Goods",
    "LT":"Capital Goods","BHEL":"Capital Goods","SUPREMEIND":"Capital Goods",
    "ASTRAL":"Capital Goods","ENRIN":"Capital Goods",
    "DATAPATTNS":"Capital Goods","SYRMA":"Capital Goods",
    # Chemicals
    "PIDILITIND":"Chemicals","PIIND":"Chemicals","SRF":"Chemicals","UPL":"Chemicals",
    "NAVINFLUOR":"Chemicals","COROMANDEL":"Chemicals",
    # Cement
    "AMBUJACEM":"Cement","SHREECEM":"Cement",
    "ULTRACEMCO":"Cement","GRASIM":"Cement",
    # Consumer Goods
    "BRITANNIA":"Consumer Goods","COLPAL":"Consumer Goods","DABUR":"Consumer Goods",
    "DMART":"Consumer Goods","GODREJCP":"Consumer Goods","GODFRYPHLP":"Consumer Goods",
    "ITC":"Consumer Goods","JUBLFOOD":"Consumer Goods","MARICO":"Consumer Goods",
    "NESTLEIND":"Consumer Goods","PAGEIND":"Consumer Goods","PATANJALI":"Consumer Goods",
    "RADICO":"Consumer Goods","TITAN":"Consumer Goods","TATACONSUM":"Consumer Goods",
    "UNITDSPR":"Consumer Goods","VBL":"Consumer Goods","KALYANKJIL":"Consumer Goods",
    "HINDUNILVR":"Consumer Goods","CROMPTON":"Consumer Goods",
    "ASIANPAINT":"Consumer Goods","INDHOTEL":"Consumer Goods",
    "TRENT":"Consumer Goods","VMM":"Consumer Goods",
    # Metals & Mining
    "HINDALCO":"Metals & Mining","HINDZINC":"Metals & Mining","JSWSTEEL":"Metals & Mining",
    "JINDALSTEL":"Metals & Mining","NATIONALUM":"Metals & Mining","NMDC":"Metals & Mining",
    "SAIL":"Metals & Mining","TATASTEEL":"Metals & Mining","VEDL":"Metals & Mining",
    # Oil & Gas
    "BPCL":"Oil & Gas","GAIL":"Oil & Gas","HINDPETRO":"Oil & Gas",
    "IOC":"Oil & Gas","OIL":"Oil & Gas","ONGC":"Oil & Gas","PETRONET":"Oil & Gas",
    "RELIANCE":"Oil & Gas","COALINDIA":"Metals & Mining",
    # Real Estate
    "DLF":"Real Estate","GODREJPROP":"Real Estate","LODHA":"Real Estate",
    "OBEROIRLTY":"Real Estate","PHOENIXLTD":"Real Estate","PRESTIGE":"Real Estate",
    # Power
    "ADANIGREEN":"Power","ADANIPOWER":"Power","ADANIENSOL":"Power",
    "JSWENERGY":"Power","NHPC":"Power","NTPC":"Power","POWERGRID":"Power",
    "SUZLON":"Power","TATAPOWER":"Power","WAAREEENER":"Power",
    "PREMIERENE":"Power","INOXWIND":"Power",
    # Healthcare
    "APOLLOHOSP":"Healthcare","FORTIS":"Healthcare","MAXHEALTH":"Healthcare",
    # Infrastructure
    "ADANIENT":"Infrastructure","ADANIPORTS":"Infrastructure",
    "GMRAIRPORT":"Infrastructure","RVNL":"Infrastructure",
    "NBCC":"Infrastructure","IREDA":"Infrastructure","MAZDOCK":"Infrastructure",
    "COCHINSHIP":"Infrastructure",
    # Telecom
    "BHARTIARTL":"Telecom","IDEA":"Telecom","INDUSTOWER":"Telecom",
    # Logistics / Aviation
    "INDIGO":"Aviation","DELHIVERY":"Logistics","CONCOR":"Logistics",
    # Others
    "ETERNAL":"E-Commerce","NYKAA":"E-Commerce","PAYTM":"Fintech","SWIGGY":"E-Commerce",
    "ATHERENERG":"Automobile","MAHABANK":"Financial Services","SAGILITY":"Healthcare",
}

def _nse_market_open():
    """Return True if NSE regular session is currently running (9:15–15:30 IST, Mon–Fri)."""
    try:
        import pytz
        from datetime import datetime, time as dtime
        ist = pytz.timezone("Asia/Kolkata")
        now = datetime.now(ist)
        if now.weekday() >= 5:
            return False
        t = now.time()
        return dtime(9, 15) <= t <= dtime(15, 30)
    except Exception:
        return False

@st.cache_data(ttl=120, show_spinner=False)
def _fetch_live_intraday(tickers_tuple):
    """Download today's 5-min bars; return {NSE_symbol: live_price}."""
    import yfinance as yf
    result = {}
    try:
        data = yf.download(list(tickers_tuple), period="1d", interval="5m",
                           auto_adjust=True, progress=False, prepost=False)
        if data.empty:
            return result
        close_df = data["Close"] if isinstance(data.columns, pd.MultiIndex) else data[["Close"]]
        for col in close_df.columns:
            nse = str(col).replace(".NS", "")
            series = close_df[col].dropna()
            if not series.empty:
                result[nse] = float(series.iloc[-1])
    except Exception:
        pass
    return result

@st.cache_data(ttl=300, show_spinner=False)
def _fetch_fno_prices():
    import yfinance as yf
    nse_syms = [nse for _, nse, _ in _FNO]
    tickers  = [f"{s}.NS" for s in nse_syms]
    result = {}
    try:
        data = yf.download(tickers, period="2d", auto_adjust=True, progress=False)
        close_df = data["Close"]
        for nse, ticker in zip(nse_syms, tickers):
            try:
                series = close_df[ticker].dropna()
                if len(series) >= 2:
                    prev, cur = float(series.iloc[-2]), float(series.iloc[-1])
                    result[nse] = (round(cur, 2), round((cur - prev) / prev * 100, 2))
                elif len(series) == 1:
                    result[nse] = (round(float(series.iloc[-1]), 2), None)
            except Exception:
                pass
    except Exception:
        pass
    return result


# ── Cached price downloads ────────────────────────────────────────────────────
@st.cache_data(ttl=86400, show_spinner=False)
def _dl_hist_1y(tickers_tuple):
    """Download 1Y daily history. Cached 24h — daily bars don't change intraday."""
    import yfinance as yf
    return yf.download(list(tickers_tuple), period="1y", auto_adjust=True, progress=False, threads=True)

@st.cache_data(ttl=86400, show_spinner=False)
def _dl_hist_3mo(tickers_tuple):
    """Download 3-month history."""
    import yfinance as yf
    return yf.download(list(tickers_tuple), period="3mo", auto_adjust=True, progress=False, threads=True)

@st.cache_data(ttl=86400, show_spinner=False)
def _dl_hist_1mo(tickers_tuple):
    """Download 1-month history."""
    import yfinance as yf
    return yf.download(list(tickers_tuple), period="1mo", auto_adjust=True, progress=False, threads=True)

@st.cache_data(ttl=300, show_spinner=False)
def _load_history():
    import os, json as _json
    base = os.path.dirname(__file__)
    xl_path    = os.path.join(base, "exports", "consolidated_history.xlsx")
    green_path = os.path.join(base, "exports", "green_history.json")

    result      = {}
    green_masks = {}

    # ── Load stock history (pandas, fast) ─────────────────────────────────────
    if not os.path.exists(xl_path):
        return result, green_masks
    try:
        xl = pd.ExcelFile(xl_path)
        for sheet in ["Probable Upside", "Support Entry", "Consolidation Breakout"]:
            if sheet in xl.sheet_names:
                result[sheet] = xl.parse(sheet)
    except Exception:
        pass

    # ── Load green flags from JSON (written by 3PM export script) ─────────────
    green_sets_hist = {}   # {sheet: {date_str: [stock, ...]}}
    try:
        if os.path.exists(green_path):
            with open(green_path, encoding="utf-8") as _f:
                green_sets_hist = _json.load(_f)
    except Exception:
        pass

    # ── Build boolean mask DataFrames aligned to each history sheet ────────────
    for sheet, df in result.items():
        if df is None or df.empty:
            continue
        date_cols   = [c for c in df.columns if str(c)[:4].isdigit()]
        sheet_green = green_sets_hist.get(sheet, {})
        mask_rows   = []
        for ri in range(len(df)):
            mask_row = []
            for col in date_cols:
                stock      = df.iloc[ri][col]
                date_str   = str(col)[:10]
                green_list = sheet_green.get(date_str, [])
                mask_row.append(bool(stock and str(stock).strip() in green_list))
            mask_rows.append(mask_row)
        green_masks[sheet] = pd.DataFrame(mask_rows, columns=date_cols, dtype=bool)

    return result, green_masks


@st.fragment
def _fno_tab():
    _s1, _s2, _s3 = st.columns(3)
    _s1.metric("📋 F&O Stocks", len(_FNO))
    _s2.markdown(f"""<div data-testid="metric-container" style="background:white;border-radius:10px;padding:1rem 1.2rem;box-shadow:0 1px 3px rgba(0,0,0,0.08);border-left:4px solid #3b82f6;">
    <div style="color:#64748b;font-size:0.72rem;text-transform:uppercase;letter-spacing:0.05em;font-weight:500;">🏦 F&O List Source</div>
    <div style="color:#0f172a;font-size:0.85rem;font-weight:600;margin-top:4px;">{_fno_source}</div>
    </div>""", unsafe_allow_html=True)
    _s3.markdown("""<div data-testid="metric-container" style="background:white;border-radius:10px;padding:1rem 1.2rem;box-shadow:0 1px 3px rgba(0,0,0,0.08);border-left:4px solid #3b82f6;">
    <div style="color:#64748b;font-size:0.72rem;text-transform:uppercase;letter-spacing:0.05em;font-weight:500;">🔄 Prices</div>
    <div style="color:#0f172a;font-size:0.85rem;font-weight:600;margin-top:4px;">On demand via yfinance</div>
    </div>""", unsafe_allow_html=True)

    if st.button("📥 Load Today's Prices", key="load_fno_prices"):
        with st.spinner("Fetching today's prices…"):
            st.session_state["fno_prices"] = _fetch_fno_prices()

    fno_df = pd.DataFrame([{
        "Stock":   f"https://www.tradingview.com/chart/?symbol=NSE:{nse_sym}",
        "Company": name,
        "_sym":    nse_sym,
    } for _, nse_sym, name in _FNO])

    _prices = st.session_state.get("fno_prices", {})
    if _prices:
        fno_df["Price (₹)"] = fno_df["_sym"].map(lambda s: _prices.get(s, (None, None))[0])
        fno_df["Day (%)"]   = fno_df["_sym"].map(lambda s: _prices.get(s, (None, None))[1])

    _fno_search = st.text_input(
        "🔍 Search by symbol or company",
        key="fno_search",
        placeholder="e.g. RELIANCE, Infosys, HDFC…",
    )
    if _fno_search.strip():
        _q = _fno_search.strip()
        _mask = (
            fno_df["_sym"].str.contains(_q, case=False, na=False)
            | fno_df["Company"].str.contains(_q, case=False, na=False)
        )
        fno_df = fno_df[_mask].reset_index(drop=True)

    fno_df = fno_df.drop(columns=["_sym"])

    _col_cfg = {
        "Stock":   st.column_config.LinkColumn("Stock", display_text=r"symbol=NSE:([^&]+)", pinned=True),
        "Company": st.column_config.TextColumn("Company"),
    }
    if _prices:
        _col_cfg["Price (₹)"] = st.column_config.NumberColumn("Price (₹)", format="₹%.2f")
        _col_cfg["Day (%)"]   = st.column_config.NumberColumn("Day (%)",   format="%.2f%%")

    st.dataframe(
        fno_df,
        use_container_width=True,
        height=min(600, 56 + len(fno_df) * 35),
        column_config=_col_cfg,
        hide_index=True,
    )
    st.caption(f"Showing {len(fno_df)} of {len(_FNO)} NSE F&O stocks")


def _load_export_section(section_key):
    """Load a screener section from today's screener_master.xlsx sheet. Returns (rows, date) or ([], None)."""
    import os as _ose, datetime as _dt
    _master = _ose.path.join(_ose.path.dirname(_ose.path.abspath(__file__)), "exports", "screener_master.xlsx")
    _today = _dt.date.today()
    # On Saturday or Sunday, look for last Friday's sheet
    _wd = _today.weekday()
    if _wd == 5:    # Saturday → 1 day back
        _lookup = str(_today - _dt.timedelta(days=1))
    elif _wd == 6:  # Sunday → 2 days back
        _lookup = str(_today - _dt.timedelta(days=2))
    else:
        _lookup = str(_today)
    if not _ose.path.exists(_master):
        return [], None
    try:
        import openpyxl as _oxl
        _wb = _oxl.load_workbook(_master, read_only=True, data_only=True)
        if _lookup not in _wb.sheetnames:
            return [], None
        _ws = _wb[_lookup]
        _raw = list(_ws.iter_rows(values_only=True))
        _yn = {"Yes": "✅", "No": "❌"}
        _tick_cols = {"Net Accum", "At Support", "Rising Lows", "Entry Trigger", "Full Trend"}
        # find the section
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
                    # Convert Yes/No to emoji, Stock name to TradingView URL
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


@st.fragment
def _upside_tab():
    _market_open = _nse_market_open()

    def _do_load_export():
        _auto, _dt = _load_export_section("PROBABLE UPSIDE")
        if _auto:
            st.session_state["swing_data"] = _auto
            st.session_state["swing_requested"] = True
            st.session_state["swing_from_export"] = _dt

    if not _market_open and "swing_data" not in st.session_state:
        _do_load_export()

    if st.button("🔮 Screen for Upside Candidates", key="load_swing"):
        st.session_state.pop("swing_data", None)
        st.session_state.pop("swing_from_export", None)
        if not _market_open:
            _do_load_export()
        # whether export loaded or not, always set swing_requested so live screener
        # runs as fallback if export returned nothing
        st.session_state["swing_requested"] = True

    if st.session_state.get("swing_from_export"):
        _edt = st.session_state["swing_from_export"]
        st.caption(f"🕐 Market closed — showing export data from {_edt}")

    if st.session_state.get("swing_requested"):
        if "swing_data" not in st.session_state:
            import yfinance as yf

            def _calc_ema(prices, n):
                k = 2 / (n + 1)
                e = prices[0]
                for p in prices[1:]:
                    e = p * k + e * (1 - k)
                return e

            with st.spinner("Downloading 1Y price history…"):
                _hist2 = _dl_hist_1y(tuple(f"{s}.NS" for _, s, _ in _FNO))
            _close_df2 = _hist2["Close"]
            _vol_df2   = _hist2["Volume"]

            # Live prices during market hours (replaces last-close for current price only)
            _live2 = {}
            if _nse_market_open():
                _tup2 = tuple(f"{s}.NS" for _, s, _ in _FNO)
                with st.spinner("Fetching live prices…"):
                    _live2 = _fetch_live_intraday(_tup2)
                st.caption(f"🟢 Live prices loaded for {len(_live2)} stocks")
            else:
                st.caption("🕐 Market closed — using last session close")

            _swing_rows = []
            _UPSIDE_BLACKLIST = set()
            _prog2 = st.progress(0, text="Screening stocks…")

            for _i2, (_sym2, _nse2, _name2) in enumerate(_FNO):
                if _nse2 in _UPSIDE_BLACKLIST:
                    continue
                _prog2.progress((_i2 + 1) / len(_FNO), text=f"Analysing {_nse2}…")
                try:
                    _ticker2 = f"{_nse2}.NS"
                    _cls_s   = _close_df2[_ticker2].dropna()
                    _vol_s   = _vol_df2[_ticker2].reindex(_cls_s.index).fillna(0)
                    _cls     = list(_cls_s.astype(float))
                    _vols    = list(_vol_s.astype(float))
                    _high_s  = _hist2["High"][_ticker2].reindex(_cls_s.index).ffill()
                    _low_s   = _hist2["Low"][_ticker2].reindex(_cls_s.index).ffill()
                    _highs   = list(_high_s.astype(float))
                    _lows    = list(_low_s.astype(float))

                    if len(_cls) < 60 or len(_highs) < 11 or len(_lows) < 11 or len(_vols) < 20:
                        continue

                    _cur    = _live2.get(_nse2, _cls[-1])  # live price if market open, else last close
                    _sma20  = sum(_cls[-20:]) / 20
                    _sma50  = sum(_cls[-min(50,  len(_cls)):]) / min(50,  len(_cls))
                    _sma200 = sum(_cls[-200:]) / 200 if len(_cls) >= 200 else sum(_cls) / len(_cls)
                    _e20    = _calc_ema(_cls[-40:],  20) if len(_cls) >= 40  else _sma20
                    _e50    = _calc_ema(_cls[-100:], 50) if len(_cls) >= 100 else _sma50

                    # hard filter: above 200 SMA
                    if _cur <= _sma200:
                        continue

                    # RSI (14)
                    _gains2  = [max(_cls[i] - _cls[i-1], 0) for i in range(1, len(_cls))]
                    _losses2 = [max(_cls[i-1] - _cls[i], 0) for i in range(1, len(_cls))]
                    _ag   = sum(_gains2[-14:])  / 14 if len(_gains2)  >= 14 else 0
                    _al   = sum(_losses2[-14:]) / 14 if len(_losses2) >= 14 else 1
                    _rsi2 = 100 if _al == 0 else 100 - (100 / (1 + _ag / _al))

                    # hard filter: not overbought
                    if _rsi2 >= 80:
                        continue

                    _ema12    = _calc_ema(_cls[-30:], 12) if len(_cls) >= 30 else _cur
                    _ema26    = _calc_ema(_cls[-50:], 26) if len(_cls) >= 50 else _cur
                    _avgv20   = sum(_vols[-20:]) / 20

                    # ── 10 setup signals ──────────────────────────────────────────
                    # 1. Golden alignment: SMA20 > SMA50
                    _golden_align  = _sma20 > _sma50

                    # 2. Full trend: SMA50 > SMA200
                    _sma_full      = _sma50 > _sma200

                    # 3. SMA20 rising: recent 5D avg > prior 5D avg
                    _sma20_rising  = (sum(_cls[-5:]) / 5) > (sum(_cls[-10:-5]) / 5)

                    # 4. MACD positive: 12 EMA > 26 EMA
                    _macd_pos      = _ema12 > _ema26

                    # 5. RSI in healthy zone: not oversold, not overbought
                    _rsi_zone      = 45 <= _rsi2 <= 72

                    # 6. Net accumulation (10D): buying vol > 120% of selling vol
                    _up_v10 = sum(_vols[i] for i in range(-10, 0) if _cls[i] >= _cls[i-1])
                    _dn_v10 = sum(_vols[i] for i in range(-10, 0) if _cls[i] <  _cls[i-1])
                    _net_accum = _up_v10 > _dn_v10 * 1.2

                    # 7. Vol dry-up: today's vol < 70% of 20D avg (sellers absent)
                    _vol_dryup = bool(_avgv20 and _vols[-1] < _avgv20 * 0.70)

                    # 8. At support: price near 20 EMA or 50 EMA
                    _at_support = (
                        (-0.02 <= (_cur / _e20 - 1) <= 0.02) or
                        (-0.01 <= (_cur / _e50 - 1) <= 0.015)
                    )

                    # 9. Rising lows (7D): floor trending up
                    _rising_lows = bool(
                        len(_lows) >= 7 and
                        _lows[-1] > _lows[-4] and _lows[-4] > _lows[-7]
                    )

                    # 10. Entry trigger: vol expanding + closing up today
                    _entry_trigger = bool(
                        len(_vols) >= 2 and len(_cls) >= 2 and
                        _vols[-1] > _vols[-2] and _cls[-1] > _cls[-2]
                    )

                    _st_score = sum([
                        _golden_align, _sma_full, _sma20_rising, _macd_pos,
                        _rsi_zone, _net_accum, _vol_dryup, _at_support,
                        _rising_lows, _entry_trigger,
                    ])

                    if _st_score == 10:
                        _quality = "Prime"
                    elif _st_score >= 8:
                        _quality = "Sweet Spot"
                    else:
                        _quality = "Strong"

                    if _st_score >= 7:
                        _vol_ratio = round(_vols[-1] / _avgv20, 2) if _avgv20 else 0.0
                        _swing_hi2 = max(_highs[-60:]) if len(_highs) >= 60 else max(_highs)
                        _tgt2      = round(max(_swing_hi2, _cur * 1.08), 2)
                        _upside2   = round((_tgt2 - _cur) / _cur * 100, 1)
                        _swing_rows.append({
                            "Stock":         f"https://www.tradingview.com/chart/?symbol=NSE:{_nse2}",
                            "Sector":        _SECTOR.get(_nse2, "Other"),
                            "Price (₹)":     round(_cur, 2),
                            "Target (₹)":    _tgt2,
                            "Upside %":      _upside2,
                            "RSI":           round(_rsi2, 1),
                            "Vol Ratio":     _vol_ratio,
                            "Net Accum":     "✅" if _net_accum      else "❌",
                            "At Support":    "✅" if _at_support     else "❌",
                            "Rising Lows":   "✅" if _rising_lows    else "❌",
                            "Entry Trigger": "✅" if _entry_trigger  else "❌",
                            "Full Trend":    "✅" if _sma_full       else "❌",
                            "Quality":       _quality,
                            "Score /10":     _st_score,
                        })
                except Exception:
                    pass

            _prog2.empty()
            st.session_state["swing_data"] = _swing_rows

        _swing_data = st.session_state.get("swing_data", [])
        if _swing_data:
            _SORT_PRIORITY = {"Prime": 0, "Sweet Spot": 1, "Strong": 2}
            _swing_df = pd.DataFrame(_swing_data)
            _swing_df["_pri"] = _swing_df["Quality"].map(_SORT_PRIORITY)
            _swing_df = (_swing_df
                         .sort_values(["_pri", "Score /10", "Vol Ratio"], ascending=[True, False, False])
                         .drop(columns=["_pri"] + [c for c in ("Chart",) if c in _swing_df.columns])
                         .head(15)
                         .reset_index(drop=True))
            _swing_df.index += 1

            _prime = (_swing_df["Quality"] == "Prime").sum()
            _sweet = (_swing_df["Quality"] == "Sweet Spot").sum()
            st.markdown(
                f"**{len(_swing_df)} candidates** found (Score ≥ 7/10)  •  "
                f"**{_prime} prime** picks (Score 10/10)  •  "
                f"**{_sweet} sweet spot** (Score 8–9/10)"
            )

            _SWING_BOOL_COLS = ["Net Accum", "At Support", "Rising Lows", "Entry Trigger", "Full Trend"]
            def _hl_swing_stock(row):
                styles = [""] * len(row)
                try:
                    if all(str(row[c]) == "✅" for c in _SWING_BOOL_COLS if c in row.index):
                        styles[row.index.get_loc("Stock")] = "background-color:#dcfce7;color:#166534;font-weight:700"
                except Exception:
                    pass
                return styles

            st.dataframe(
                _swing_df.style.apply(_hl_swing_stock, axis=1),
                use_container_width=True,
                height=min(600, 56 + len(_swing_df) * 35),
                column_config={
                    "Stock":          st.column_config.LinkColumn("Stock", display_text=r"symbol=NSE:([^&]+)", pinned=True),
                    "Sector":         st.column_config.TextColumn("Sector"),
                    "Price (₹)":      st.column_config.NumberColumn("Price (₹)",     format="₹%.2f"),
                    "Target (₹)":     st.column_config.NumberColumn("Target (₹)",    format="₹%.2f"),
                    "Upside %":       st.column_config.NumberColumn("Upside %",       format="+%.1f%%"),
                    "RSI":            st.column_config.NumberColumn("RSI",            format="%.1f"),
                    "Vol Ratio":      st.column_config.NumberColumn("Vol Ratio",      format="%.2fx"),
                    "Net Accum":      st.column_config.TextColumn("Net Accum (10D)"),
                    "At Support":     st.column_config.TextColumn("At Support"),
                    "Rising Lows":    st.column_config.TextColumn("Rising Lows"),
                    "Entry Trigger":  st.column_config.TextColumn("Entry Trigger"),
                    "Full Trend":     st.column_config.TextColumn("SMA50>SMA200"),
                    "Quality":        st.column_config.TextColumn("Quality"),
                    "Score /10":      st.column_config.NumberColumn("Score /10",      format="%d ⭐"),
                },
            )
            st.caption(
                "10 signals — Golden align · Full trend · SMA20 rising · MACD+ · RSI 45–72 · "
                "Net accum 10D · Vol dry-up · At support · Rising lows · Entry trigger  "
                "•  Hard filters: above SMA200 · RSI < 80  "
                "•  Quality: Prime (10/10) · Sweet Spot (8–9) · Strong (7)  "
                "•  ⚠️ For informational purposes only — not financial advice"
            )
        else:
            st.info("No stocks met the screening criteria. Try again during market hours.")


@st.fragment
def _support_tab():
    _market_open = _nse_market_open()

    def _do_load_export():
        _auto, _dt = _load_export_section("SUPPORT ENTRY")
        if _auto:
            st.session_state["support_data"] = _auto
            st.session_state["support_requested"] = True
            st.session_state["support_from_export"] = _dt

    if not _market_open and "support_data" not in st.session_state:
        _do_load_export()

    if st.button("🎯 Find Support Entry Setups", key="load_support"):
        st.session_state.pop("support_data", None)
        st.session_state.pop("support_from_export", None)
        if not _market_open:
            _do_load_export()
        st.session_state["support_requested"] = True

    if st.session_state.get("support_from_export"):
        _edt = st.session_state["support_from_export"]
        st.caption(f"🕐 Market closed — showing export data from {_edt}")

    if st.session_state.get("support_requested"):
        if "support_data" not in st.session_state:
            import yfinance as yf

            with st.spinner("Downloading 1Y price history…"):
                _dh3 = _dl_hist_1y(tuple(f"{s}.NS" for _, s, _ in _FNO))
            _cl3  = _dh3["Close"]
            _lo3  = _dh3["Low"]
            _hi3  = _dh3["High"]
            _vl3  = _dh3["Volume"]

            # Live prices during market hours
            _live3 = {}
            if _nse_market_open():
                _tup3 = tuple(f"{s}.NS" for _, s, _ in _FNO)
                with st.spinner("Fetching live prices…"):
                    _live3 = _fetch_live_intraday(_tup3)
                st.caption(f"🟢 Live prices loaded for {len(_live3)} stocks")
            else:
                st.caption("🕐 Market closed — using last session close")

            _sup_rows = []
            _prog3 = st.progress(0, text="Scanning support levels…")

            for _i3, (_, _nse3, _) in enumerate(_FNO):
                _prog3.progress((_i3 + 1) / len(_FNO), text=f"Scanning {_nse3}…")
                try:
                    _tk3  = f"{_nse3}.NS"
                    _cs3  = _cl3[_tk3].dropna()
                    _c3   = list(_cs3.astype(float))
                    _l3   = list(_lo3[_tk3].dropna().astype(float))
                    _h3s  = list(_hi3[_tk3].dropna().astype(float))
                    _v3   = list(_vl3[_tk3].reindex(_cs3.index).fillna(0).astype(float))

                    if len(_c3) < 60 or len(_l3) < 10 or len(_h3s) < 10 or len(_v3) < 20:
                        continue

                    _p3     = _live3.get(_nse3, _c3[-1])  # live price if market open, else last close
                    _avgv3  = sum(_v3[-20:]) / 20 if len(_v3) >= 20 else 0

                    # SMA levels
                    _sm20_3  = sum(_c3[-20:]) / 20
                    _sm50_3  = sum(_c3[-min(50, len(_c3)):]) / min(50, len(_c3))
                    _sm200_3 = sum(_c3[-200:]) / 200 if len(_c3) >= 200 else sum(_c3) / len(_c3)

                    # hard filter: above 200 SMA
                    if _p3 <= _sm200_3:
                        continue

                    # ── Swing lows in last 90 bars (5-bar pivot each side) ────
                    _slows3 = []
                    _st3 = max(5, len(_l3) - 90)
                    for _si in range(_st3, len(_l3) - 5):
                        if (all(_l3[_si] <= _l3[_si - k] for k in range(1, 6) if _si - k >= 0)
                                and all(_l3[_si] <= _l3[_si + k] for k in range(1, 6))):
                            _slows3.append(_l3[_si])

                    # ── Support candidates at or below current price ───────────
                    _sups3 = [s for s in _slows3 if s <= _p3]
                    for _sm3 in [_sm20_3, _sm50_3, _sm200_3]:
                        if _sm3 and _sm3 <= _p3:
                            _sups3.append(_sm3)
                    if not _sups3:
                        continue

                    _near3 = max(_sups3)   # closest support below price
                    _gap3  = (_p3 - _near3) / _near3 * 100

                    # hard filter: must be close to support (tightened to 2.5%)
                    if not (0 <= _gap3 <= 2.5):
                        continue

                    # Pullback from 20D high
                    _hi20_3 = max(_h3s[-20:]) if len(_h3s) >= 20 else max(_h3s)
                    _pb3    = (_hi20_3 - _p3) / _hi20_3 * 100
                    # hard filter: pullback must not be too deep (downtrend risk)
                    if not (3 <= _pb3 <= 15):
                        continue

                    # hard filter: must be a pullback in an uptrend (SMA50 rising)
                    _sma50_20ago_hf = sum(_c3[-70:-20]) / 50 if len(_c3) >= 70 else None
                    if not (_sma50_20ago_hf and _sm50_3 >= _sma50_20ago_hf * 0.995):
                        continue

                    # RSI (Wilder's)
                    _g3  = [max(_c3[i] - _c3[i-1], 0) for i in range(1, len(_c3))]
                    _ls3 = [max(_c3[i-1] - _c3[i], 0) for i in range(1, len(_c3))]
                    if len(_g3) >= 14:
                        _ag3 = sum(_g3[:14]) / 14
                        _al3 = sum(_ls3[:14]) / 14
                        for _gi, _lsi in zip(_g3[14:], _ls3[14:]):
                            _ag3 = (_ag3 * 13 + _gi) / 14
                            _al3 = (_al3 * 13 + _lsi) / 14
                        _rsi3 = 100 - (100 / (1 + _ag3 / max(_al3, 1e-10)))
                    else:
                        _rsi3 = 50.0

                    # ── 10 Base Formation Signals ──────────────────────────────

                    # 1. Close to support (gap ≤ 1.5%)
                    _at_sup3 = _gap3 <= 1.5

                    # 2. Prior uptrend: SMA50 now >= SMA50 from 20 days ago
                    _sma50_20ago_s   = sum(_c3[-70:-20]) / 50 if len(_c3) >= 70 else None
                    _prior_uptrend_s = bool(_sma50_20ago_s and _sm50_3 >= _sma50_20ago_s)

                    # 3. Confluence: 2+ support sources within 1.5% of nearest support
                    _all_sups3   = [s for s in [_sm20_3, _sm50_3, _sm200_3] + _slows3 if s and s <= _p3]
                    _confluence3 = sum(1 for s in _all_sups3 if abs(s - _near3) / _near3 <= 0.015) >= 2

                    # 4. Support tested ≥ 2 times (proven level); touches in last 30 bars count double
                    _sup_touches, _in_zone = 0, False
                    for _idx3, _li in enumerate(_l3[-120:]):
                        _at_sup_b = abs(_li - _near3) / _near3 <= 0.02
                        if _at_sup_b and not _in_zone:
                            _sup_touches += 2 if _idx3 >= 90 else 1  # recent touch = double weight
                        _in_zone = _at_sup_b
                    _proven_sup = _sup_touches >= 2

                    # 5. Base formation: last 5D price range < 5% (tight consolidation)
                    _base5_range = (max(_h3s[-5:]) - min(_l3[-5:])) / _p3 if len(_h3s) >= 5 else 1.0
                    _base_forming = _base5_range < 0.05

                    # 6. Volume condition: split into two sub-signals
                    _vol5  = sum(_v3[-5:])  / 5  if len(_v3) >= 5  else _avgv3
                    _vol10 = sum(_v3[-15:-5]) / 10 if len(_v3) >= 15 else _avgv3
                    _vol_quiet3 = bool(_vol10 > 0 and _vol5 < _vol10)   # sellers exhausting
                    _vol_surge3 = bool(_avgv3 and _v3[-1] > _avgv3 * 1.5 and _c3[-1] > _c3[-2])  # reversal surge
                    _vol_cond3  = _vol_quiet3 or _vol_surge3

                    # 7. RSI reset: cooled to bottom zone (not in freefall, not already bounced)
                    _rsi_reset = 30 <= _rsi3 <= 55

                    # 8. Lows stable: recent actual lows not making lower lows
                    _lows_stable = bool(len(_l3) >= 8 and min(_l3[-3:]) >= min(_l3[-8:-3]))

                    # 9. Reversal candle: lower wick rejection OR 2-day consecutive up close
                    _lower_wick3 = (
                        abs(_l3[-1] - _near3) / _near3 <= 0.02 and
                        (_c3[-1] - _l3[-1]) / max(_c3[-1], 1) > 0.005
                    )
                    _bounce3 = (len(_c3) >= 3 and _c3[-1] > _c3[-2] and _c3[-2] > _c3[-3]
                                and len(_l3) >= 3 and _l3[-3] <= _near3 * 1.02)
                    _reversal = _lower_wick3 or _bounce3

                    # 10. Entry trigger: vol > 1.2x 20D avg + up close (early sign) OR breaking above base top (strong sign)
                    _base_top   = max(_c3[-6:-1]) if len(_c3) >= 6 else _c3[-2]
                    _vol_exp3   = bool(_avgv3 and _v3[-1] > _avgv3 * 1.2 and _c3[-1] > _c3[-2])
                    _break_up3  = bool(_c3[-1] > _base_top and _avgv3 and _v3[-1] > _avgv3 * 1.2)
                    _entry3     = _vol_exp3 or _break_up3

                    # 11. Near 52W low: stock within 15% of its 52-week low (structural floor)
                    _low52w     = min(_l3[-252:]) if len(_l3) >= 252 else min(_l3)
                    _near_52w   = (_p3 - _low52w) / max(_low52w, 1) <= 0.15

                    _sc3 = sum([
                        _at_sup3, _prior_uptrend_s, _confluence3, _proven_sup,
                        _base_forming, _vol_cond3, _rsi_reset,
                        _lows_stable, _reversal, _entry3, _near_52w,
                    ])

                    if _sc3 >= 6:
                        _buy_lo3  = round(_near3 * 0.99, 2)
                        _buy_hi3  = round(_near3 * 1.02, 2)
                        _stop3    = round(_near3 * 0.97, 2)
                        # target: prior swing high (last 60D) or +8% whichever is higher
                        _swing_hi = max(_h3s[-60:]) if len(_h3s) >= 60 else max(_h3s)
                        _tgt3     = round(max(_swing_hi, _p3 * 1.08), 2)
                        _rwd3     = round((_tgt3 - _p3) / _p3 * 100, 1)
                        _rsk3     = round((_p3 - _stop3) / _p3 * 100, 1)
                        _rr3      = round(_rwd3 / _rsk3, 1) if _rsk3 > 0 else 0.0

                        # hard filter: R:R must be worthwhile
                        if _rr3 < 1.5:
                            continue

                        # Support type label
                        if _sm200_3 and abs(_near3 - _sm200_3) / _sm200_3 < 0.012:
                            _stype3 = "SMA 200"
                        elif abs(_near3 - _sm50_3) / _sm50_3 < 0.012:
                            _stype3 = "SMA 50"
                        elif abs(_near3 - _sm20_3) / _sm20_3 < 0.012:
                            _stype3 = "SMA 20"
                        else:
                            _stype3 = "Swing Low"

                        _sup_rows.append({
                            "Stock":         f"https://www.tradingview.com/chart/?symbol=NSE:{_nse3}",
                            "Sector":        _SECTOR.get(_nse3, "Other"),
                            "Price (₹)":     round(_p3, 2),
                            "Support (₹)":   round(_near3, 2),
                            "Support Type":  _stype3,
                            "Gap %":         round(_gap3, 2),
                            "Pullback %":    round(_pb3, 1),
                            "RSI":           round(_rsi3, 1),
                            "Base Range %":  round(_base5_range * 100, 1),
                            "Prior Trend":   "✅" if _prior_uptrend_s else "❌",
                            "Confluence":    "✅" if _confluence3     else "❌",
                            "Vol Quiet":     "✅" if _vol_quiet3      else "❌",
                            "Vol Surge":     "✅" if _vol_surge3      else "❌",
                            "Lows Stable":   "✅" if _lows_stable     else "❌",
                            "Reversal":      "✅" if _reversal        else "❌",
                            "Entry Trigger": "✅" if _entry3          else "❌",
                            "Buy Zone":      f"₹{_buy_lo3}–{_buy_hi3}",
                            "Target (₹)":   _tgt3,
                            "Upside %":     _rwd3,
                            "Stop (₹)":     _stop3,
                            "R:R":          _rr3,
                            "Near 52W Low": "✅" if _near_52w else "❌",
                            "Score /11":     _sc3,
                        })
                except Exception:
                    pass

            _prog3.empty()
            st.session_state["support_data"] = _sup_rows

        _sup_data = st.session_state.get("support_data", [])
        if _sup_data:
            _sup_df = (
                pd.DataFrame(_sup_data)
                .sort_values(["Score /11", "R:R", "Gap %"], ascending=[False, False, True])
                .head(15)
                .reset_index(drop=True)
            )
            _sup_df = _sup_df.drop(columns=[c for c in ("Chart",) if c in _sup_df.columns])
            _sup_df.index += 1

            _strong3 = (_sup_df["Score /11"] >= 9).sum()
            st.markdown(
                f"**{len(_sup_df)} stocks** found at key support levels  •  "
                f"**{_strong3} high-conviction setups** (Score ≥ 9/11)"
            )

            def _hl_sup_stock(row):
                styles = [""] * len(row)
                try:
                    if str(row.get("Entry Trigger", "")) == "✅":
                        styles[row.index.get_loc("Stock")] = "background-color:#dcfce7;color:#166534;font-weight:700"
                except Exception:
                    pass
                return styles

            st.dataframe(
                _sup_df.style.apply(_hl_sup_stock, axis=1),
                use_container_width=True,
                height=min(600, 56 + len(_sup_df) * 35),
                column_config={
                    "Stock":          st.column_config.LinkColumn("Stock", display_text=r"symbol=NSE:([^&]+)", pinned=True),
                    "Sector":         st.column_config.TextColumn("Sector"),
                    "Price (₹)":      st.column_config.NumberColumn("Price (₹)",     format="₹%.2f"),
                    "Support (₹)":    st.column_config.NumberColumn("Support (₹)",   format="₹%.2f"),
                    "Support Type":   st.column_config.TextColumn("Support Type"),
                    "Gap %":          st.column_config.NumberColumn("Gap %",          format="%.2f%%"),
                    "Pullback %":     st.column_config.NumberColumn("Pullback %",     format="%.1f%%"),
                    "RSI":            st.column_config.NumberColumn("RSI",            format="%.1f"),
                    "Base Range %":   st.column_config.NumberColumn("Base Range 5D",  format="%.1f%%"),
                    "Prior Trend":    st.column_config.TextColumn("Prior Trend"),
                    "Confluence":     st.column_config.TextColumn("Confluence"),
                    "Vol Quiet":      st.column_config.TextColumn("Vol Quiet"),
                    "Vol Surge":      st.column_config.TextColumn("Vol Surge"),
                    "Lows Stable":    st.column_config.TextColumn("Lows Stable"),
                    "Reversal":       st.column_config.TextColumn("Reversal"),
                    "Entry Trigger":  st.column_config.TextColumn("Entry Trigger"),
                    "Near 52W Low":   st.column_config.TextColumn("Near 52W Low"),
                    "Buy Zone":       st.column_config.TextColumn("Buy Zone"),
                    "Target (₹)":    st.column_config.NumberColumn("Target (₹)",     format="₹%.2f"),
                    "Upside %":      st.column_config.NumberColumn("Upside %",        format="+%.1f%%"),
                    "Stop (₹)":      st.column_config.NumberColumn("Stop (₹)",       format="₹%.2f"),
                    "R:R":            st.column_config.NumberColumn("Reward:Risk",    format="%.1f:1"),
                    "Score /11":      st.column_config.NumberColumn("Score /11",      format="%d ⭐"),
                },
            )

            with st.expander("ℹ️ How the Support Entry Screener works"):
                st.markdown("""
    | Signal | What it detects |
    |---|---|
    | **At Support (gap ≤ 1.5%)** | Price sitting right on support — optimal entry zone |
    | **Prior Trend** | SMA50 now ≥ SMA50 from 20 days ago — pullback in an uptrend, not a breakdown |
    | **Confluence** | 2+ support sources (swing low + SMA) within 1.5% — significantly stronger level |
    | **Proven Support** | Level tested and held ≥ 2 times in past 120 days; recent touches (last 30 bars) count double |
    | **Base Forming** | Last 5D price range < 5% — stock consolidating tightly, not falling |
    | **Vol Quiet** | 5-day avg volume below prior 10-day avg — sellers exhausting, base building |
    | **Vol Surge** | Today's volume > 1.5× 20D avg with up close — reversal confirmed by buyers |
    | **RSI Reset (30–55)** | RSI cooled to bottom zone — stock has genuinely pulled back, not already mid-bounce |
    | **Lows Stable** | Recent close ≥ close 5 days ago — trend floor holding |
    | **Reversal Candle** | Lower wick rejection at support OR 2 consecutive up-close days |
    | **Entry Trigger** | Volume > 1.2× 20D avg + up close today (early sign) OR price breaking above 5D base top |
    | **Near 52W Low** | Price within 15% of 52-week low — structural floor, limited downside to structure |

    **Hard filters:** Above SMA200 · Price within 2.5% of support · Pullback 3–15% from 20D high · R:R ≥ 1.5
    **Swing lows:** Identified using 5-bar pivot (more meaningful than 3-bar)
    **Target** = prior 60D swing high or +8% (whichever is higher) · **Stop** = 3% below support
    ⚠️ For informational purposes only — not financial advice
    """)
        else:
            st.info("No stocks found at key support levels right now. Try during or after a broader market pullback.")


@st.fragment
def _consol_tab():
    _market_open = _nse_market_open()

    def _do_load_export():
        _auto, _dt = _load_export_section("CONSOLIDATION BREAKOUT")
        if _auto:
            st.session_state["consol_data"] = _auto
            st.session_state["consol_requested"] = True
            st.session_state["consol_from_export"] = _dt

    if not _market_open and "consol_data" not in st.session_state:
        _do_load_export()

    if st.button("🔲 Find Consolidation Setups", key="load_consol"):
        st.session_state.pop("consol_data", None)
        st.session_state.pop("consol_from_export", None)
        if not _market_open:
            _do_load_export()
        st.session_state["consol_requested"] = True

    if st.session_state.get("consol_from_export"):
        _edt = st.session_state["consol_from_export"]
        st.caption(f"🕐 Market closed — showing export data from {_edt}")

    if st.session_state.get("consol_requested"):
        if "consol_data" not in st.session_state:

            import yfinance as yf

            with st.spinner("Downloading 1Y price history…"):
                _dh4 = _dl_hist_1y(tuple(f"{s}.NS" for _, s, _ in _FNO))
            _cl4  = _dh4["Close"]
            _hi4  = _dh4["High"]
            _lo4  = _dh4["Low"]
            _vl4  = _dh4["Volume"]

            _con_rows = []
            _prog4 = st.progress(0, text="Scanning consolidation patterns…")

            for _i4, (_, _nse4, _) in enumerate(_FNO):
                _prog4.progress((_i4 + 1) / len(_FNO), text=f"Scanning {_nse4}…")
                try:
                    _tk4  = f"{_nse4}.NS"
                    _cs4  = _cl4[_tk4].dropna()
                    _c4   = list(_cs4.astype(float))
                    _h4   = list(_hi4[_tk4].dropna().astype(float))
                    _l4   = list(_lo4[_tk4].reindex(_cs4.index).ffill().astype(float))
                    _v4   = list(_vl4[_tk4].reindex(_cs4.index).fillna(0).astype(float))

                    if len(_c4) < 35 or len(_l4) < 30:
                        continue

                    _p4 = _c4[-1]

                    # ── Range metrics ──────────────────────────────────────────
                    _range10 = (max(_h4[-10:]) - min(_l4[-10:])) / _p4 * 100
                    _range30 = (max(_h4[-30:]) - min(_l4[-30:])) / _p4 * 100

                    # Hard filter: high-low range must be tight (< 6%) and stock above SMA50
                    _sma50_4_pre = sum(_c4[-min(50, len(_c4)):]) / min(50, len(_c4))
                    if _range10 > 6 or _c4[-1] <= _sma50_4_pre:
                        continue
                    # Range must be shrinking to less than half of 30D range
                    _range_contract = _range10 < _range30 * 0.50

                    # ── Days in consolidation: expand lookback until range exceeds 6% ──
                    _days_consol = 10
                    for _ext in range(11, min(60, len(_c4))):
                        _r_ext = (max(_h4[-_ext:]) - min(_l4[-_ext:])) / _p4 * 100
                        if _r_ext > 8:
                            break
                        _days_consol = _ext

                    # Hard filter: base must be at least 15 days
                    if _days_consol < 15:
                        continue

                    # ── Prior move strength: stock must have gained ≥ 8% in 40D before consolidation ──
                    _pre_start4  = max(0, len(_c4) - _days_consol - 1)
                    _pre_40_4    = max(0, _pre_start4 - 40)
                    _prior_move4 = ((_c4[_pre_start4] - _c4[_pre_40_4]) / _c4[_pre_40_4] * 100
                                    if _c4[_pre_40_4] > 0 else 0)
                    _strong_move4 = _prior_move4 >= 8.0

                    # ── Volume pattern: high before consolidation → quiet now ──
                    _pre_vol5_4  = (sum(_v4[max(0, _pre_start4 - 5):_pre_start4]) / 5
                                    if _pre_start4 >= 5 else 0)
                    _avgv5_now4  = sum(_v4[-5:]) / 5 if len(_v4) >= 5 else 0
                    _vol_pattern4 = bool(_pre_vol5_4 > 0 and _avgv5_now4 > 0
                                         and _pre_vol5_4 >= _avgv5_now4 * 1.5)

                    # ── Bollinger Band squeeze ─────────────────────────────────
                    _sma20_4 = sum(_c4[-20:]) / 20
                    _std20   = (sum((x - _sma20_4) ** 2 for x in _c4[-20:]) / 20) ** 0.5
                    _bb_w    = 4 * _std20 / _sma20_4 * 100  # BB width %

                    # Compare to BB width 15 days ago
                    _sma20_p = sum(_c4[-35:-15]) / 20
                    _std20_p = (sum((x - _sma20_p) ** 2 for x in _c4[-35:-15]) / 20) ** 0.5
                    _bb_w_p  = 4 * _std20_p / _sma20_p * 100
                    _bb_squeeze = _bb_w < _bb_w_p * 0.8  # current BB width < 80% of prior

                    # ── Position in range — replaced by breakout imminence below ──
                    _high20_4 = max(_h4[-20:]) if len(_h4) >= 20 else max(_h4)

                    # ── Volume dry-up ──────────────────────────────────────────
                    _avgv5_4  = sum(_v4[-5:])  / 5  if len(_v4) >= 5  else 0
                    _avgv20_4 = sum(_v4[-20:]) / 20 if len(_v4) >= 20 else 0
                    _vol_dry  = bool(_avgv20_4 and _avgv5_4 < _avgv20_4 * 0.75)
                    _vol_ratio = round(_avgv5_4 / _avgv20_4, 2) if _avgv20_4 else 1.0

                    # ── SMA20 flat ─────────────────────────────────────────────
                    _sma20_5d = sum(_c4[-25:-5]) / 20 if len(_c4) >= 25 else _sma20_4
                    _sma_flat = abs(_sma20_4 - _sma20_5d) / _sma20_4 < 0.012

                    # ── Trend: price above SMA20 and SMA200 ───────────────────
                    _sma50_4     = sum(_c4[-min(50, len(_c4)):]) / min(50, len(_c4))
                    _sm200_4     = sum(_c4[-200:]) / 200 if len(_c4) >= 200 else None
                    _above_sma20  = _p4 > _sma20_4
                    _above_sma200 = bool(_sm200_4 and _p4 > _sm200_4)

                    # ── Prior uptrend: SMA50 was rising 20 days before consolidation ──
                    _sma50_20ago   = sum(_c4[-70:-20]) / 50 if len(_c4) >= 70 else None
                    _prior_uptrend = bool(_sma50_20ago and _sma50_4 >= _sma50_20ago)

                    # ── RSI (Wilder's EMA) ─────────────────────────────────────
                    _g4  = [max(_c4[i] - _c4[i-1], 0) for i in range(1, len(_c4))]
                    _ls4 = [max(_c4[i-1] - _c4[i], 0) for i in range(1, len(_c4))]
                    if len(_g4) >= 14:
                        _ag4 = sum(_g4[:14]) / 14
                        _al4 = sum(_ls4[:14]) / 14
                        for _gi4, _lsi4 in zip(_g4[14:], _ls4[14:]):
                            _ag4 = (_ag4 * 13 + _gi4) / 14
                            _al4 = (_al4 * 13 + _lsi4) / 14
                        _rsi4 = 100 - (100 / (1 + _ag4 / max(_al4, 1e-10)))
                    else:
                        _rsi4 = 50.0
                    _rsi_ok4 = 45 <= _rsi4 <= 68

                    # ── Breakout level = 0.5% above consolidation-period high ──
                    _brk4       = round(max(_h4[-_days_consol:]) * 1.005, 2)
                    _pct_to_brk = round((_brk4 - _p4) / _p4 * 100, 2)

                    # ── Breakout imminence: price within 1.5% of breakout level ──
                    _near_brk4  = 0 <= _pct_to_brk <= 1.5

                    # ── Stop and Target (measured move) ───────────────────────
                    _consol_lo4  = min(_l4[-_days_consol:])
                    _consol_hi4  = max(_c4[-_days_consol:])
                    _stop4       = round(_consol_lo4 * 0.98, 2)
                    _rsk4        = round((_p4 - _stop4) / _p4 * 100, 1)
                    _tgt4        = round(_brk4 + (_consol_hi4 - _consol_lo4), 2)
                    _rwd4        = round((_tgt4 - _p4) / _p4 * 100, 1)
                    _rr4         = round(_rwd4 / _rsk4, 1) if _rsk4 > 0 else 0.0
                    if _rr4 < 1.5:
                        continue

                    # ── Entry Trigger ─────────────────────────────────────────
                    _vol_exp4  = bool(len(_v4) >= 2 and _v4[-1] > _v4[-2] and _c4[-1] > _c4[-2])
                    _break_up4 = bool(_c4[-1] > _brk4 and _avgv20_4 and _v4[-1] > _avgv20_4 * 0.8)
                    _entry4    = _vol_exp4 or _break_up4

                    # ── Score /10 ──────────────────────────────────────────────
                    _sc4 = sum([
                        _strong_move4,                   # prior move ≥ 8% before consolidation
                        _vol_pattern4,                   # high vol before → quiet now
                        _range_contract,                 # range shrinking to < 50% of 30D range
                        _bb_squeeze,                     # Bollinger bands squeezing
                        _near_brk4,                      # price within 1.5% of breakout level
                        _vol_dry,                        # volume declining = accumulation
                        _sma_flat,                       # SMA20 flat = sideways action
                        _above_sma200,                   # price above SMA200 = long-term uptrend
                        _prior_uptrend,                  # SMA50 was rising before consolidating
                        _rsi_ok4,                        # RSI 45-68: coiled, not extended
                    ])

                    if _sc4 >= 7:
                        _con_rows.append({
                            "Stock":        f"https://www.tradingview.com/chart/?symbol=NSE:{_nse4}",
                            "Sector":       _SECTOR.get(_nse4, "Other"),
                            "Price (₹)":    round(_p4, 2),
                            "Breakout ₹":   _brk4,
                            "To Breakout%": _pct_to_brk,
                            "Target ₹":     _tgt4,
                            "Upside %":     _rwd4,
                            "Stop ₹":       _stop4,
                            "Risk %":       _rsk4,
                            "R:R":          _rr4,
                            "Days Consol.": _days_consol,
                            "10D Range %":  round(_range10, 2),
                            "BB Width %":   round(_bb_w, 2),
                            "Vol Ratio":    _vol_ratio,
                            "RSI":          round(_rsi4, 1),
                            "SMA Flat":     "✅" if _sma_flat       else "❌",
                            "Prior Move":   "✅" if _strong_move4   else "❌",
                            "Vol Pattern":  "✅" if _vol_pattern4   else "❌",
                            "Near Breakout":"✅" if _near_brk4      else "❌",
                            "BB Squeeze":   "✅" if _bb_squeeze     else "❌",
                            "Above SMA200": "✅" if _above_sma200   else "❌",
                            "Prior Trend":  "✅" if _prior_uptrend  else "❌",
                            "Entry Trigger":"✅" if _entry4         else "❌",
                            "Score /10":    _sc4,
                        })
                except Exception:
                    pass

            _prog4.empty()
            st.session_state["consol_data"] = _con_rows

        _con_data = st.session_state.get("consol_data", [])
        # Guard: clear stale cache if rows are missing expected columns
        if _con_data and isinstance(_con_data, list) and _con_data:
            if "Score /10" not in _con_data[0]:
                st.session_state.pop("consol_data", None)
                st.session_state.pop("consol_requested", None)
                _con_data = []
        if _con_data:
            _con_df = (
                pd.DataFrame(_con_data)
                .sort_values(["Score /10", "Days Consol.", "10D Range %"],
                             ascending=[False, False, True])
                .head(15)
                .reset_index(drop=True)
            )
            _con_df = _con_df.drop(columns=[c for c in ("Chart",) if c in _con_df.columns])
            _con_df.index += 1

            _strong4 = (_con_df["Score /10"] >= 8).sum()
            st.markdown(
                f"**{len(_con_df)} stocks** in tight consolidation — watch for breakout above the Breakout ₹ level  •  "
                f"**{_strong4} high-conviction setups** (Score ≥ 8/10)"
            )

            _CON_BOOL_COLS = ["SMA Flat", "Prior Move", "Vol Pattern", "Near Breakout", "BB Squeeze", "Above SMA200", "Prior Trend", "Entry Trigger"]
            def _hl_con_stock(row):
                styles = [""] * len(row)
                try:
                    if str(row.get("Entry Trigger", "")) == "✅":
                        styles[row.index.get_loc("Stock")] = "background-color:#dcfce7;color:#166534;font-weight:700"
                except Exception:
                    pass
                return styles

            st.dataframe(
                _con_df.style.apply(_hl_con_stock, axis=1),
                use_container_width=True,
                height=min(600, 56 + len(_con_df) * 35),
                column_config={
                    "Stock":        st.column_config.LinkColumn("Stock", display_text=r"symbol=NSE:([^&]+)", pinned=True),
                    "Sector":       st.column_config.TextColumn("Sector"),
                    "Price (₹)":   st.column_config.NumberColumn("Price (₹)",      format="₹%.2f"),
                    "Breakout ₹":  st.column_config.NumberColumn("Breakout ₹",     format="₹%.2f"),
                    "To Breakout%":st.column_config.NumberColumn("To Breakout %",  format="%.2f%%"),
                    "Target ₹":    st.column_config.NumberColumn("Target ₹",       format="₹%.2f"),
                    "Upside %":    st.column_config.NumberColumn("Upside %",        format="+%.1f%%"),
                    "Stop ₹":      st.column_config.NumberColumn("Stop ₹",         format="₹%.2f"),
                    "Risk %":      st.column_config.NumberColumn("Risk %",          format="%.1f%%"),
                    "R:R":         st.column_config.NumberColumn("Reward:Risk",     format="%.1f:1"),
                    "Days Consol.":st.column_config.NumberColumn("Days Consol.",   format="%d days"),
                    "10D Range %": st.column_config.NumberColumn("10D Range %",    format="%.2f%%"),
                    "BB Width %":  st.column_config.NumberColumn("BB Width %",     format="%.2f%%"),
                    "Vol Ratio":   st.column_config.NumberColumn("Vol Ratio",      format="%.2fx"),
                    "RSI":         st.column_config.NumberColumn("RSI",            format="%.1f"),
                    "SMA Flat":    st.column_config.TextColumn("SMA Flat"),
                    "Prior Move":  st.column_config.TextColumn("Prior Move ≥8%"),
                    "Vol Pattern": st.column_config.TextColumn("Vol Pattern"),
                    "Near Breakout":st.column_config.TextColumn("Near Breakout"),
                    "BB Squeeze":  st.column_config.TextColumn("BB Squeeze"),
                    "Above SMA200":st.column_config.TextColumn("Above SMA200"),
                    "Prior Trend":  st.column_config.TextColumn("Prior Trend"),
                    "Entry Trigger":st.column_config.TextColumn("Entry Trigger"),
                    "Score /10":   st.column_config.NumberColumn("Score /10",      format="%d"),
                },
            )

            with st.expander("ℹ️ How the Consolidation Breakout Screener works"):
                st.markdown("""
    | Signal | What it detects |
    |---|---|
    | **Prior Move ≥8%** | Stock gained ≥ 8% in the 40 days before consolidation started — confirms real momentum, not random sideways |
    | **Vol Pattern** | Volume in 5 days before consolidation ≥ 1.2× current 5-day avg — classic high-vol move → quiet rest signature |
    | **Range Contraction** | 10-day range < 50% of 30-day range — the range is actively shrinking |
    | **BB Squeeze** | Current Bollinger Band width < 80% of its level 15 days ago — volatility compressing |
    | **Near Breakout** | Price within 1.5% of breakout level — imminent, not just potential |
    | **Vol Dry-up** | 5-day avg volume < 85% of 20-day avg — sellers absent, accumulation underway |
    | **SMA Flat** | SMA20 moved < 1.2% over the past 5 days — confirms sideways / base-building action |
    | **Above SMA200** | Price above SMA200 — long-term uptrend intact, not a dead-cat bounce |
    | **Prior Uptrend** | SMA50 now ≥ SMA50 from 20 days ago — stock was rising before it started consolidating |
    | **RSI 45–68** | RSI in neutral-to-firm zone — coiled but not overbought |

    **Hard filters:** 10D range < 4% · Min 15 days consolidation · Price above SMA50
    **Score /10** — min 7 required to appear (raised from 6 for higher conviction).
    **Sorted by:** Score (desc) → Days Consolidating (desc) → Range % (asc) — longest, tightest coils first.
    **Entry signal:** Watch for a close above **Breakout ₹** on above-average volume.
    **Target ₹** — measured move: breakout level + height of the consolidation range.
    **Stop ₹** — 2% below the lowest close of the consolidation period.
    ⚠️ For informational purposes only — not financial advice.
    """)
        else:
            st.info("No consolidation setups found right now. They appear after a period of trending followed by sideways action.")


@st.fragment
def _backtest_tab():
    if st.button("📊 Run Backtest", key="run_analysis_bt"):
        st.session_state.pop("analysis_bt_data", None)
        st.session_state["analysis_bt_requested"] = True

    if st.session_state.get("analysis_bt_requested") and "analysis_bt_data" not in st.session_state:
        import yfinance as yf
        from openpyxl import load_workbook

        HIST_FILE = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "exports", "consolidated_history.xlsx")
        SHEETS    = ["Probable Upside", "Support Entry", "Consolidation Breakout"]

        if not _os.path.exists(HIST_FILE):
            st.warning("consolidated_history.xlsx not found. Run the daily export first.")
            st.session_state.pop("analysis_bt_requested", None)
        else:
            # ── Read wide-format history ───────────────────────────────────────────
            wb  = load_workbook(HIST_FILE, read_only=True, data_only=True)
            raw_picks = []   # (screener, date_str, stock)

            for sheet_name in SHEETS:
                if sheet_name not in wb.sheetnames:
                    continue
                ws      = wb[sheet_name]
                rows    = list(ws.iter_rows(values_only=True))
                if not rows:
                    continue
                headers = rows[0]   # row 1 = date headers

                # collect last 7 unique trading dates for this sheet
                valid_dates = []
                for h in headers:
                    if not h:
                        continue
                    try:
                        d = _dt.date.fromisoformat(str(h)[:10])
                        if d.weekday() < 5:   # trading days only
                            valid_dates.append(str(d))
                    except Exception:
                        pass
                last7 = sorted(set(valid_dates))[-15:]

                for ci, h in enumerate(headers):
                    if not h:
                        continue
                    try:
                        d_str = str(_dt.date.fromisoformat(str(h)[:10]))
                    except Exception:
                        continue
                    if d_str not in last7:
                        continue
                    for row in rows[1:]:
                        if ci >= len(row) or not row[ci]:
                            continue
                        sym = str(row[ci]).strip()
                        if sym and sym.upper() != "NONE":
                            raw_picks.append({"Screener": sheet_name, "Date": d_str, "Stock": sym})

            wb.close()

            if not raw_picks:
                st.warning("No picks found in consolidated_history.xlsx.")
                st.session_state.pop("analysis_bt_requested", None)
            else:
                picks_df = pd.DataFrame(raw_picks)
                picks_df["Date"] = pd.to_datetime(picks_df["Date"])
                all_syms   = picks_df["Stock"].unique().tolist()
                bt_tickers = [f"{s}.NS" for s in all_syms]

                with st.spinner(f"Downloading 3-month prices for {len(bt_tickers)} stocks…"):
                    dh = _dl_hist_3mo(tuple(bt_tickers))
                try:
                    bt_close = {}
                    try:
                        sub = dh["Close"]
                    except KeyError:
                        sub = None
                    if sub is not None:
                        if isinstance(sub, pd.Series):
                            s = sub.dropna()
                            if len(s): bt_close[bt_tickers[0]] = s
                        else:
                            for col in sub.columns:
                                s = sub[col].dropna()
                                if len(s): bt_close[col] = s
                except Exception:
                    bt_close = {}

                today_ts  = pd.Timestamp.today().normalize()
                bt_rows   = []

                for _, row in picks_df.iterrows():
                    pick_date = row["Date"]
                    sym       = row["Stock"]
                    tkr       = f"{sym}.NS"
                    if tkr not in bt_close:
                        continue

                    prices     = bt_close[tkr].sort_index()
                    dates_list = list(prices.index)

                    # last trading day on or before pick_date
                    pick_pos = None
                    for i, d in enumerate(dates_list):
                        if d <= pick_date:
                            pick_pos = i
                    if pick_pos is None:
                        continue
                    pick_px = float(prices.iloc[pick_pos])

                    def _fwd(offset):
                        idx = pick_pos + offset
                        if idx >= len(dates_list) or dates_list[idx] > today_ts:
                            return None, None
                        p = float(prices.iloc[idx])
                        return round(p, 2), round((p - pick_px) / pick_px * 100, 2)

                    p1, r1 = _fwd(1)
                    p3, r3 = _fwd(3)
                    p5, r5 = _fwd(5)
                    p7, r7 = _fwd(7)

                    bt_rows.append({
                        "Screener": row["Screener"],
                        "Date":     str(pick_date.date()),
                        "Stock":    sym,
                        "Pick ₹":   round(pick_px, 2),
                        "D+1 %":    r1,
                        "D+3 %":    r3,
                        "D+5 %":    r5,
                        "D+7 %":    r7,
                    })

                st.session_state["analysis_bt_data"] = bt_rows

    if "analysis_bt_data" in st.session_state:
        bt_rows = st.session_state["analysis_bt_data"]

        if not bt_rows:
            st.info("Picks found but all forward prices are pending — check back after the next trading session.")
        else:
            bt_df = pd.DataFrame(bt_rows)

            def _hr(s):
                v = s.dropna()
                return f"{(v > 0).mean()*100:.1f}%" if len(v) else "N/A"
            def _avg(s):
                v = s.dropna()
                return f"{v.mean():.2f}%" if len(v) else "N/A"
            def _stats(df, label):
                r = {"Group": label, "Picks": len(df)}
                for h, col in [("1D","D+1 %"),("3D","D+3 %"),("5D","D+5 %"),("7D","D+7 %")]:
                    v = df[col].dropna()
                    r[f"Hit Rate {h}"]   = f"{(v>0).mean()*100:.1f}%" if len(v) else "N/A"
                    r[f"Avg Return {h}"] = f"{v.mean():.2f}%"          if len(v) else "N/A"
                return r

            # ── Overall summary ───────────────────────────────────────────────────
            st.markdown("#### Overall Summary")
            m1, m2, m3, m4, m5, m6 = st.columns(6)
            for col, label, val in [
                (m1, "Total Picks",   len(bt_df)),
                (m2, "Dates Covered", bt_df["Date"].nunique()),
                (m3, "Hit Rate 1D",   _hr(bt_df["D+1 %"])),
                (m4, "Hit Rate 3D",   _hr(bt_df["D+3 %"])),
                (m5, "Hit Rate 5D",   _hr(bt_df["D+5 %"])),
                (m6, "Hit Rate 7D",   _hr(bt_df["D+7 %"])),
            ]:
                col.metric(label, val)

            # ── Per-screener summary ──────────────────────────────────────────────
            st.markdown("#### By Screener")
            scr_cols = st.columns(3)
            for ci, screener in enumerate(["Probable Upside", "Support Entry", "Consolidation Breakout"]):
                sub = bt_df[bt_df["Screener"] == screener]
                if len(sub) == 0:
                    continue
                scr_cols[ci].markdown(
                    f"**{screener}** ({len(sub)} picks)  \n"
                    f"Hit Rate — 1D: {_hr(sub['D+1 %'])} · 3D: {_hr(sub['D+3 %'])} · 5D: {_hr(sub['D+5 %'])} · 7D: {_hr(sub['D+7 %'])}  \n"
                    f"Avg Return — 1D: {_avg(sub['D+1 %'])} · 3D: {_avg(sub['D+3 %'])} · 5D: {_avg(sub['D+5 %'])} · 7D: {_avg(sub['D+7 %'])}"
                )

            # ── Pick-by-pick table ─────────────────────────────────────────────────
            st.markdown("#### Pick-by-Pick Results")
            fc1, fc2, fc3 = st.columns(3)
            screener_filter = fc1.selectbox(
                "Filter by screener",
                ["All"] + ["Probable Upside", "Support Entry", "Consolidation Breakout"],
                key="bt_screener_filter"
            )
            all_dates = ["All"] + sorted(bt_df["Date"].unique().tolist(), reverse=True)
            date_filter = fc2.selectbox("Filter by date", all_dates, key="bt_date_filter")
            stock_filter = fc3.text_input("Search by stock", placeholder="e.g. RELIANCE", key="bt_stock_filter")

            disp = bt_df.copy()
            if screener_filter != "All":
                disp = disp[disp["Screener"] == screener_filter]
            if date_filter != "All":
                disp = disp[disp["Date"] == date_filter]
            if stock_filter.strip():
                disp = disp[disp["Stock"].str.contains(stock_filter.strip(), case=False, na=False)]

            st.dataframe(
                disp[["Screener","Date","Stock","Pick ₹","D+1 %","D+3 %","D+5 %","D+7 %"]],
                use_container_width=True,
                height=min(700, 56 + len(disp) * 35),
                column_config={
                    "Pick ₹": st.column_config.NumberColumn("Pick Price", format="₹%.2f"),
                    "D+1 %":  st.column_config.NumberColumn("D+1 Return", format="%+.2f%%"),
                    "D+3 %":  st.column_config.NumberColumn("D+3 Return", format="%+.2f%%"),
                    "D+5 %":  st.column_config.NumberColumn("D+5 Return", format="%+.2f%%"),
                    "D+7 %":  st.column_config.NumberColumn("D+7 Return", format="%+.2f%%"),
                },
                hide_index=True,
            )

            # ── Save Excel (upsert — update pending returns, append new picks) ────────
            bt_out = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "exports", "backtest_results.xlsx")
            try:
                _RET_COLS = ["D+1 %", "D+3 %", "D+5 %", "D+7 %"]
                _KEY_COLS = ["Screener", "Date", "Stock"]

                def _upsert(existing, new):
                    if existing is None or len(existing) == 0:
                        return new.copy()
                    for df in [existing, new]:
                        for c in _KEY_COLS:
                            if c in df.columns:
                                df[c] = df[c].astype(str).str.strip()
                    key_idx = {(r["Screener"], r["Date"], r["Stock"]): i
                               for i, r in existing.iterrows()}
                    new_rows = []
                    for _, row in new.iterrows():
                        k = (str(row["Screener"]), str(row["Date"]), str(row["Stock"]))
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

                if _os.path.exists(bt_out):
                    try:
                        existing_picks = pd.read_excel(bt_out, sheet_name="Pick Results", dtype=str)
                        combined = _upsert(existing_picks, bt_df.astype(str))
                    except Exception:
                        combined = bt_df.astype(str)
                else:
                    combined = bt_df.astype(str)

                for col in ["D+1 %", "D+3 %", "D+5 %", "D+7 %"]:
                    combined[col] = pd.to_numeric(combined[col], errors="coerce")

                # keep only last 30 days
                combined["Date"] = pd.to_datetime(combined["Date"], errors="coerce")
                cutoff = pd.Timestamp.today() - pd.Timedelta(days=30)
                combined = combined[combined["Date"] >= cutoff]
                combined["Date"] = combined["Date"].dt.strftime("%Y-%m-%d")

                summary_rows = [_stats(combined, "All Picks")]
                for screener in ["Probable Upside", "Support Entry", "Consolidation Breakout"]:
                    sub = combined[combined["Screener"] == screener]
                    if len(sub):
                        summary_rows.append(_stats(sub, screener))
                _write_formatted_excel(bt_out, {
                    "Pick Results": combined,
                    "Summary":      pd.DataFrame(summary_rows),
                })
            except Exception:
                pass
            st.caption(f"📁 Saved to exports/backtest_results.xlsx ({len(combined)} total rows)")


# ── Industry stocks popup dialog ───────────────────────────────────────────────
@st.dialog("Industry Stocks", width="large")
def _show_industry_stocks_dialog(industry_name, stock_rows):
    st.markdown(
        f"<div style='font-size:1.1rem;font-weight:700;color:#0f172a;margin-bottom:0.6rem;'>"
        f"🏭 {industry_name} &nbsp;<span style='font-size:0.8rem;font-weight:400;"
        f"color:#64748b;'>{len(stock_rows)} stocks</span></div>",
        unsafe_allow_html=True,
    )

    def _dp(v):
        if v is None: return "—"
        return f"{'+'if v>=0 else ''}{v:.2f}%"

    _s_df = pd.DataFrame([{
        "Symbol":  f"https://www.tradingview.com/chart/?symbol=NSE:{r['Symbol']}",
        "Company": r["Company"],
        "1D (%)":  _dp(r["1D (%)"]),
        "1W (%)":  _dp(r["1W (%)"]),
        "1M (%)":  _dp(r["1M (%)"]),
    } for r in stock_rows])

    st.dataframe(
        _s_df,
        use_container_width=True,
        height=min(600, 56 + len(_s_df) * 38),
        column_config={
            "Symbol":  st.column_config.LinkColumn("Symbol", display_text=r"symbol=NSE:([^&]+)", pinned=True),
            "Company": st.column_config.TextColumn("Company"),
            "1D (%)":  st.column_config.TextColumn("1D (%)"),
            "1W (%)":  st.column_config.TextColumn("1W (%)"),
            "1M (%)":  st.column_config.TextColumn("1M (%)"),
        },
        hide_index=True,
    )
    st.caption("Sorted by 1M return · click symbol to open TradingView chart")


@st.fragment
def _industry_tab():
    if st.button("📊 Load Industry Performance", key="load_industry_perf"):
        st.session_state.pop("industry_perf_data", None)
        st.session_state["industry_perf_requested"] = True

    if st.session_state.get("industry_perf_requested"):
        if "industry_perf_data" not in st.session_state:
            import yfinance as yf

            _nse_syms_ip = [nse for _, nse, _ in _FNO]
            _tickers_ip  = [f"{s}.NS" for s in _nse_syms_ip]

            with st.spinner("Fetching 1-month price data for industry analysis…"):
                _ip_hist = _dl_hist_1mo(tuple(_tickers_ip))

            try:
                # CNX 500 index (single ticker, fast)
                _cnx_1d = _cnx_1w = _cnx_1m = None
                for _cnx_try in ["^CNX500", "CNX500.NS", "^NSEI"]:
                    try:
                        _cnx_hist = yf.download(_cnx_try, period="1mo", auto_adjust=True, progress=False)
                        _cnx_raw  = _cnx_hist["Close"] if "Close" in _cnx_hist.columns else _cnx_hist.iloc[:, 0]
                        if hasattr(_cnx_raw, "columns"):
                            _cnx_raw = _cnx_raw.iloc[:, 0]
                        _cnx_series = _cnx_raw.dropna()
                        if len(_cnx_series) >= 2:
                            _cnx_1m = round((_cnx_series.iloc[-1] / _cnx_series.iloc[0]  - 1) * 100, 2)
                            _cnx_1d = round((_cnx_series.iloc[-1] / _cnx_series.iloc[-2] - 1) * 100, 2)
                            _w_idx  = max(0, len(_cnx_series) - 6)
                            _cnx_1w = round((_cnx_series.iloc[-1] / _cnx_series.iloc[_w_idx] - 1) * 100, 2)
                            break
                    except Exception:
                        pass

                _ip_close = _ip_hist["Close"]

                # Per-stock returns + per-industry stock lists
                _stock_returns      = {}
                _stocks_by_industry = {}
                for _nse_sym, _tick in zip(_nse_syms_ip, _tickers_ip):
                    try:
                        _s = _ip_close[_tick].dropna() if _tick in _ip_close.columns else pd.Series([], dtype=float)
                        if len(_s) >= 2:
                            _r1d = round((_s.iloc[-1] / _s.iloc[-2] - 1) * 100, 2)
                            _r1w = round((_s.iloc[-1] / _s.iloc[max(0, len(_s) - 6)] - 1) * 100, 2)
                            _r1m = round((_s.iloc[-1] / _s.iloc[0] - 1) * 100, 2)
                            _stock_returns[_nse_sym] = (_r1d, _r1w, _r1m)
                            _sec_key = _SECTOR.get(_nse_sym, "Other")
                            _stocks_by_industry.setdefault(_sec_key, []).append({
                                "Symbol":  _nse_sym,
                                "Company": _COMPANY_NAMES_MERGED.get(_nse_sym, _nse_sym),
                                "1D (%)":  _r1d,
                                "1W (%)":  _r1w,
                                "1M (%)":  _r1m,
                            })
                    except Exception:
                        pass

                # Sort each industry's stocks by 1M return descending
                for _sec_key in _stocks_by_industry:
                    _stocks_by_industry[_sec_key].sort(
                        key=lambda r: r["1M (%)"] if r["1M (%)"] is not None else -999,
                        reverse=True,
                    )

                # Aggregate by sector
                _sector_data = {}
                for _sym, (_r1d, _r1w, _r1m) in _stock_returns.items():
                    _sec = _SECTOR.get(_sym, "Other")
                    if _sec not in _sector_data:
                        _sector_data[_sec] = {"1d": [], "1w": [], "1m": [], "count": 0}
                    _sector_data[_sec]["1d"].append(_r1d)
                    _sector_data[_sec]["1w"].append(_r1w)
                    _sector_data[_sec]["1m"].append(_r1m)
                    _sector_data[_sec]["count"] += 1

                _industry_rows = []
                for _sec, _vals in _sector_data.items():
                    _avg1d = round(sum(_vals["1d"]) / len(_vals["1d"]), 2) if _vals["1d"] else None
                    _avg1w = round(sum(_vals["1w"]) / len(_vals["1w"]), 2) if _vals["1w"] else None
                    _avg1m = round(sum(_vals["1m"]) / len(_vals["1m"]), 2) if _vals["1m"] else None
                    _vs1d  = round(_avg1d - _cnx_1d, 2) if (_avg1d is not None and _cnx_1d is not None) else None
                    _vs1w  = round(_avg1w - _cnx_1w, 2) if (_avg1w is not None and _cnx_1w is not None) else None
                    _vs1m  = round(_avg1m - _cnx_1m, 2) if (_avg1m is not None and _cnx_1m is not None) else None
                    _industry_rows.append({
                        "Industry":      _sec,
                        "Stocks":        _vals["count"],
                        "1D (%)":        _avg1d,
                        "1W (%)":        _avg1w,
                        "1M (%)":        _avg1m,
                        "vs CNX500 1D":  _vs1d,
                        "vs CNX500 1W":  _vs1w,
                        "vs CNX500 1M":  _vs1m,
                    })

                # Sort by 1W return descending (best performers first)
                _industry_rows.sort(key=lambda r: r["1W (%)"] if r["1W (%)"] is not None else -999, reverse=True)

                st.session_state["industry_perf_data"] = {
                    "rows":               _industry_rows,
                    "cnx_1d":             _cnx_1d,
                    "cnx_1w":             _cnx_1w,
                    "cnx_1m":             _cnx_1m,
                    "stocks_by_industry": _stocks_by_industry,
                }
            except Exception as _ip_err:
                st.error(f"Failed to fetch industry data: {_ip_err}")

        _ipd = st.session_state.get("industry_perf_data")
        if _ipd:
            _cnx_1d_v = _ipd["cnx_1d"]
            _cnx_1w_v = _ipd["cnx_1w"]
            _cnx_1m_v = _ipd["cnx_1m"]

            # CNX 500 reference bar
            _cnx_cols = st.columns(3)
            for _ci, (_lbl, _val) in enumerate([
                ("CNX 500 · 1D", _cnx_1d_v),
                ("CNX 500 · 1W", _cnx_1w_v),
                ("CNX 500 · 1M", _cnx_1m_v),
            ]):
                _color   = "#16a34a" if (_val or 0) >= 0 else "#dc2626"
                _val_str = f'{"+" if _val >= 0 else ""}{_val}%' if _val is not None else "N/A"
                _cnx_cols[_ci].markdown(f"""
    <div style="background:white;border-radius:10px;padding:0.9rem 1.1rem;
         box-shadow:0 1px 3px rgba(0,0,0,0.08);border-left:4px solid {_color};margin-bottom:0.8rem;">
        <div style="color:#64748b;font-size:0.72rem;text-transform:uppercase;
             letter-spacing:0.05em;font-weight:500;">{_lbl}</div>
        <div style="color:{_color};font-size:1.1rem;font-weight:700;margin-top:4px;">
            {_val_str}
        </div>
    </div>""", unsafe_allow_html=True)

            _ind_df = pd.DataFrame(_ipd["rows"])

            def _fmt_pct(v):
                if v is None or (isinstance(v, float) and pd.isna(v)):
                    return "—"
                sign = "+" if v >= 0 else ""
                return f"{sign}{v:.2f}%"

            def _fmt_vs(v):
                if v is None or (isinstance(v, float) and pd.isna(v)):
                    return "—"
                sign = "▲" if v > 0 else ("▼" if v < 0 else "–")
                return f"{sign} {abs(v):.2f}%"

            _disp_df = _ind_df.copy()
            for _col in ["1D (%)", "1W (%)", "1M (%)"]:
                _disp_df[_col] = _disp_df[_col].apply(_fmt_pct)
            for _col in ["vs CNX500 1D", "vs CNX500 1W", "vs CNX500 1M"]:
                _disp_df[_col] = _disp_df[_col].apply(_fmt_vs)

            # Key counter — incrementing it forces a fresh dataframe render (clears selection)
            st.session_state.setdefault("_ind_tbl_key",      0)
            st.session_state.setdefault("_pending_industry", None)

            _ind_sel = st.dataframe(
                _disp_df,
                key=f"ind_tbl_{st.session_state['_ind_tbl_key']}",
                use_container_width=True,
                height=min(700, 56 + len(_disp_df) * 38),
                selection_mode="single-row",
                on_select="rerun",
                column_config={
                    "Industry":      st.column_config.TextColumn("Industry"),
                    "Stocks":        st.column_config.NumberColumn("Stocks", format="%d"),
                    "1D (%)":        st.column_config.TextColumn("1D Avg (%)"),
                    "1W (%)":        st.column_config.TextColumn("1W Avg (%)"),
                    "1M (%)":        st.column_config.TextColumn("1M Avg (%)"),
                    "vs CNX500 1D":  st.column_config.TextColumn("vs CNX 500 · 1D"),
                    "vs CNX500 1W":  st.column_config.TextColumn("vs CNX 500 · 1W"),
                    "vs CNX500 1M":  st.column_config.TextColumn("vs CNX 500 · 1M"),
                },
                hide_index=True,
            )
            st.caption("Sorted by 1M return · click any row to see the stocks in that industry")

            _sel_rows = _ind_sel.selection.rows if _ind_sel.selection else []

            # New row clicked — save industry, bump key (clears tick), rerun to show dialog
            if _sel_rows and st.session_state["_pending_industry"] is None:
                _sel_industry = _disp_df.iloc[_sel_rows[0]]["Industry"]
                _sbi          = _ipd.get("stocks_by_industry", {})
                if _sel_industry in _sbi:
                    st.session_state["_pending_industry"] = _sel_industry
                    st.session_state["_ind_tbl_key"]     += 1
                    st.rerun()

            # Show dialog for the pending industry, then clear it so it won't reopen
            if st.session_state["_pending_industry"] is not None:
                _sbi      = _ipd.get("stocks_by_industry", {})
                _ind_name = st.session_state["_pending_industry"]
                st.session_state["_pending_industry"] = None
                if _ind_name in _sbi:
                    _show_industry_stocks_dialog(_ind_name, _sbi[_ind_name])


@st.fragment
def _history_tab():
    import os as _os2
    hist, green_masks = _load_history()

    master_path = _os2.path.join(_os2.path.dirname(__file__), "exports", "screener_master.xlsx")
    master_dates = []
    if _os2.path.exists(master_path):
        try:
            _xl_sheets = pd.ExcelFile(master_path)
            master_dates = [s for s in _xl_sheets.sheet_names if str(s)[:4].isdigit()]
        except Exception:
            master_dates = []

    sections = [
        ("🔮 Probable Upside",       "Probable Upside",       "PROBABLE UPSIDE"),
        ("🎯 Support Entry",          "Support Entry",          "SUPPORT ENTRY"),
        ("🔲 Consolidation Breakout", "Consolidation Breakout", "CONSOLIDATION BREAKOUT"),
    ]
    htab1, htab2, htab3 = st.tabs([s[0] for s in sections])
    for htab, (label, sheet_name, section_key) in zip([htab1, htab2, htab3], sections):
        with htab:
            df = hist.get(sheet_name)
            if df is None or df.empty:
                st.info("No history data available yet.")
                continue

            date_cols = [c for c in df.columns if str(c)[:4].isdigit()]
            last7 = list(reversed(date_cols[-7:]))

            display = df[last7].copy().head(15)
            display.columns = [str(c)[:10] for c in display.columns]
            display.index = range(1, len(display) + 1)
            display = display.fillna("—")

            # Build green mask aligned to display, capture by value to avoid closure bug
            gm = green_masks.get(sheet_name)
            _gm_sub = None
            if gm is not None and not gm.empty:
                _cols = [c for c in last7 if c in gm.columns]
                _gm_sub = gm[_cols].copy().head(15)
                _gm_sub.columns = [str(c)[:10] for c in _gm_sub.columns]
                _gm_sub.index   = range(len(_gm_sub))

            st.caption(f"Top picks across the last {len(last7)} sessions · newest left. Select a date below for full details.")
            # Render as HTML table — pandas Styler is unreliable for pure-string
            # dataframes in Streamlit; HTML gives guaranteed green cell rendering.
            _th_s = ("padding:5px 10px;font-size:12px;font-weight:600;text-align:left;"
                     "border-bottom:2px solid #e5e7eb;background:#f9fafb;color:#374151;"
                     "white-space:nowrap;position:sticky;top:0;z-index:1;")
            _td_b = "padding:4px 10px;font-size:12px;border-bottom:1px solid #f3f4f6;white-space:nowrap;"
            _hdr = f'<th style="{_th_s}width:26px;">#</th>'
            for _dc in display.columns:
                _hdr += f'<th style="{_th_s}">{_dc}</th>'
            _body = ""
            for _ii, _idx in enumerate(display.index):
                _ri = _idx - 1
                _row_bg = "#ffffff" if _ii % 2 == 0 else "#f9fafb"
                _row_cells = (f'<td style="{_td_b}color:#9ca3af;text-align:right;'
                              f'background:{_row_bg};">{_idx}</td>')
                for _dc in display.columns:
                    _v = display.at[_idx, _dc]
                    _is_green = (
                        _gm_sub is not None and _dc in _gm_sub.columns
                        and 0 <= _ri < len(_gm_sub) and bool(_gm_sub.at[_ri, _dc])
                    )
                    if _is_green:
                        _cs = f"{_td_b}background:#dcfce7;color:#166534;font-weight:700;"
                    else:
                        _cs = f"{_td_b}background:{_row_bg};color:#374151;"
                    if _v and _v != "—":
                        _tv = f"https://www.tradingview.com/chart/?symbol=NSE:{_v}"
                        _inner = (f'<a href="{_tv}" target="_blank" '
                                  f'style="color:inherit;text-decoration:none;">{_v}</a>')
                    else:
                        _inner = _v
                    _row_cells += f'<td style="{_cs}">{_inner}</td>'
                _body += f'<tr>{_row_cells}</tr>'
            st.markdown(
                f'<div style="overflow-x:auto;overflow-y:auto;max-height:520px;'
                f'border-radius:8px;border:1px solid #e5e7eb;">'
                f'<table style="width:100%;border-collapse:collapse;">'
                f'<thead><tr>{_hdr}</tr></thead><tbody>{_body}</tbody>'
                f'</table></div>',
                unsafe_allow_html=True
            )

            # ── Detail table ──────────────────────────────────────────────────
            if master_dates:
                st.markdown("---")
                sel_date = st.selectbox(
                    "Full details for date", master_dates, index=0,
                    key=f"hist_sel_{sheet_name}"
                )
                try:
                    _xl_m = pd.ExcelFile(master_path)
                    if sel_date in _xl_m.sheet_names:
                        _raw = _xl_m.parse(sel_date, header=None, dtype=str).fillna("")
                        _detail_df = None
                        for _ri, _rrow in _raw.iterrows():
                            _cell0 = str(_rrow.iloc[0]).strip().upper()
                            if section_key in _cell0:
                                if _ri + 1 < len(_raw):
                                    _hdrs = [str(v).strip() for v in _raw.iloc[_ri + 1] if str(v).strip() and str(v).strip() != "None"]
                                    _data = []
                                    for _j in range(_ri + 2, len(_raw)):
                                        _vals = [str(v).strip() for v in _raw.iloc[_j]]
                                        if all(v in ("", "nan", "None") for v in _vals[:3]):
                                            break
                                        _data.append(_vals[:len(_hdrs)])
                                    if _data:
                                        _detail_df = pd.DataFrame(_data, columns=_hdrs)
                                        _detail_df = _detail_df[_detail_df["Stock"].str.len() > 0]
                                        _detail_df = _detail_df[_detail_df["Stock"] != "Stock"]
                                        _detail_df = _detail_df.reset_index(drop=True)
                                        _detail_df.index += 1
                                break
                        if _detail_df is not None and not _detail_df.empty:
                            _show = [c for c in _detail_df.columns if c.lower() not in ("chart", "none", "")]
                            _det_show = _detail_df[_show].copy()
                            _det_col_cfg = {}
                            if "Stock" in _det_show.columns:
                                _det_show["Stock"] = _det_show["Stock"].apply(
                                    lambda s: f"https://www.tradingview.com/chart/?symbol=NSE:{s}" if s else s
                                )
                                _det_col_cfg["Stock"] = st.column_config.LinkColumn(
                                    "Stock", display_text=r"symbol=NSE:([^&]+)", pinned=True
                                )

                            # Apply green row highlight matching main-tab logic
                            _SWING_BOOL = ["Net Accum", "At Support", "Rising Lows", "Entry Trigger", "Full Trend"]
                            def _hl_detail_row(row):
                                styles = [""] * len(row)
                                try:
                                    if sheet_name == "Probable Upside":
                                        is_green = all(str(row.get(c, "")) == "Yes" for c in _SWING_BOOL if c in row.index)
                                    else:
                                        is_green = str(row.get("Entry Trigger", "")) == "Yes"
                                    if is_green:
                                        styles = ["background-color:#dcfce7;color:#166534;font-weight:700"] * len(row)
                                except Exception:
                                    pass
                                return styles

                            st.dataframe(
                                _det_show.style.apply(_hl_detail_row, axis=1),
                                column_config=_det_col_cfg, use_container_width=True, height=560
                            )
                        else:
                            st.info(f"No {sheet_name} data for {sel_date}.")
                except Exception:
                    st.info(f"Could not load details for {sel_date}.")


# ── Fundamental Screener — module-level cache (survives reruns) ───────────────
@st.cache_resource
def _get_fs_cache():
    return {
        "all_data": None, "filtered": None, "not_found": None, "excel_path": None,
        "running": False, "done": False, "progress": 0.0, "progress_text": "",
    }

_fs_cache = _get_fs_cache()


def _run_screener_bg():
    """Background thread: runs screener without blocking the UI."""
    import os, sys, datetime, threading
    from concurrent.futures import ThreadPoolExecutor, as_completed

    _dir = os.path.dirname(os.path.abspath(__file__))
    if _dir not in sys.path:
        sys.path.insert(0, _dir)
    from fundamental_screener import fetch_fundamentals, passes_filters, write_excel, STOCKS

    total      = len(STOCKS)
    results_map = {}
    lock       = threading.Lock()

    def _fetch(sym):
        result = fetch_fundamentals(sym)
        with lock:
            results_map[sym] = result
            done = len(results_map)
            _fs_cache["progress"]      = done / total
            _fs_cache["progress_text"] = f"Fetching fundamentals… {done} / {total}"

    with ThreadPoolExecutor(max_workers=5) as exc:
        exc.map(_fetch, STOCKS)

    _fs_cache["progress_text"] = "Saving Excel…"
    all_data  = [v for s in STOCKS for v in [results_map.get(s)] if v is not None]
    not_found = [s for s in STOCKS if results_map.get(s) is None]
    filtered  = [d for d in all_data if all(passes_filters(d))]

    exports_dir = os.path.join(_dir, "exports")
    os.makedirs(exports_dir, exist_ok=True)
    date_str = datetime.date.today().strftime("%Y%m%d")
    out_path = os.path.join(exports_dir, f"fundamental_screener_{date_str}.xlsx")
    write_excel(filtered, all_data, not_found, out_path)

    _fs_cache["all_data"]   = all_data
    _fs_cache["filtered"]   = filtered
    _fs_cache["not_found"]  = not_found
    _fs_cache["excel_path"] = out_path
    _fs_cache["running"]    = False
    _fs_cache["done"]       = True


def _fundamental_tab():
    import os, sys, glob, threading
    from streamlit_autorefresh import st_autorefresh

    _dir = os.path.dirname(os.path.abspath(__file__))
    if _dir not in sys.path:
        sys.path.insert(0, _dir)
    from fundamental_screener import passes_filters, STOCKS, PE_LIMIT

    st.markdown("""
    <div class="section-header">
        <span class="section-header-title">🔬 Fundamental Screener</span>
        <span class="section-badge">PE &lt; 40 · Profit Growing</span>
    </div>
    <div class="section-body">
    """, unsafe_allow_html=True)

    c1, c2 = st.columns([4, 1])
    with c1:
        st.markdown(
            f'<div style="color:#475569;font-size:0.88rem;padding-top:6px">'
            f'Screens <b>{len(STOCKS)}</b> NSE stocks for <b>PE &lt; {PE_LIMIT}</b> and '
            f'<b>net profit growing for 2+ consecutive years</b>. '
            f'Est. time: 2–4 min.</div>',
            unsafe_allow_html=True
        )
    with c2:
        run_btn = st.button(
            "🚀 Run Screener",
            type="primary",
            use_container_width=True,
            disabled=bool(_fs_cache.get("running")),
        )

    # Launch background thread on click — no st.rerun() so the tab stays selected
    if run_btn and not _fs_cache.get("running"):
        _fs_cache.update({
            "running": True, "done": False, "all_data": None,
            "progress": 0.0, "progress_text": "Starting…",
        })
        threading.Thread(target=_run_screener_bg, daemon=True).start()

    # Show progress bar while running (autorefresh also set up here)
    if _fs_cache.get("running"):
        st_autorefresh(interval=3000, key="fs_poll")
        st.progress(
            float(_fs_cache.get("progress", 0.0)),
            text=_fs_cache.get("progress_text", "Running…"),
        )
        st.markdown("</div>", unsafe_allow_html=True)
        return

    # ── Results ───────────────────────────────────────────────────────────────
    all_data   = _fs_cache.get("all_data")
    filtered   = _fs_cache.get("filtered") or []
    not_found  = _fs_cache.get("not_found") or []
    excel_path = _fs_cache.get("excel_path")

    if all_data is None:
        exports_dir = os.path.join(_dir, "exports")
        existing = sorted(glob.glob(os.path.join(exports_dir, "fundamental_screener_*.xlsx")), reverse=True)
        if existing:
            st.info(f"Previous run: **{os.path.basename(existing[0])}** — click **🚀 Run Screener** to refresh.")
        else:
            st.info("Click **🚀 Run Screener** to start. Estimated time: 2–4 minutes.")
        st.markdown("</div>", unsafe_allow_html=True)
        return

    # Metrics
    pe_pass     = sum(1 for d in all_data if passes_filters(d)[0])
    profit_pass = sum(1 for d in all_data if passes_filters(d)[1])

    mc1, mc2, mc3, mc4, mc5 = st.columns(5)
    mc1.metric("Stocks Screened", len(all_data))
    mc2.metric("PE < 40", pe_pass)
    mc3.metric("Profit Growing", profit_pass)
    mc4.metric("Both Filters ✅", len(filtered))
    mc5.metric("Not Found", len(not_found))

    if excel_path and os.path.exists(excel_path):
        with open(excel_path, "rb") as fh:
            st.download_button(
                "⬇️ Download Excel",
                data=fh.read(),
                file_name=os.path.basename(excel_path),
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )

    _PCT_COLS  = ["Growth Y1%", "Growth Y2%", "vs EMA200%", "1Y Ret%", "2Y Ret%", "3M Ret%"]
    _PASS_COLS = ["PE < 40", "Profit ↑"]
    _COL_CFG   = {c: st.column_config.NumberColumn(c, format="%.1f%%") for c in _PCT_COLS}
    _COL_CFG["PE"]         = st.column_config.NumberColumn("PE", format="%.1f")
    _COL_CFG["Price ₹"]    = st.column_config.NumberColumn("Price ₹", format="₹%.2f")
    _COL_CFG["Mkt Cap Cr"] = st.column_config.NumberColumn("Mkt Cap Cr", format="%.0f")
    _COL_CFG["NP Y1 Cr"]   = st.column_config.NumberColumn("NP Y1 Cr", format="%.2f")
    _COL_CFG["NP Y2 Cr"]   = st.column_config.NumberColumn("NP Y2 Cr", format="%.2f")
    _COL_CFG["NP Y3 Cr"]   = st.column_config.NumberColumn("NP Y3 Cr", format="%.2f")

    def _build_df(data_list):
        rows = []
        for d in data_list:
            pe_ok, pr_ok = passes_filters(d)
            rows.append({
                "Symbol"     : d["symbol"],
                "Company"    : d["name"],
                "Sector"     : d["sector"],
                "Price ₹"    : d["price"],
                "PE"         : d["pe"],
                "Mkt Cap Cr" : d["mcap_cr"],
                "NP Y1 Cr"   : d["y1"],
                "NP Y2 Cr"   : d["y2"],
                "NP Y3 Cr"   : d["y3"],
                "Growth Y1%" : d["g1"],
                "Growth Y2%" : d["g2"],
                "vs EMA200%" : d.get("vs_ema200"),
                "1Y Ret%"    : d.get("ret_1y"),
                "2Y Ret%"    : d.get("ret_2y"),
                "3M Ret%"    : d.get("ret_3m"),
                "PE < 40"    : "✅" if pe_ok else "❌",
                "Profit ↑"   : "✅" if pr_ok else "❌",
            })
        return pd.DataFrame(rows)

    def _style(df):
        def pct_color(val):
            try:
                return "color:#16a34a;font-weight:600" if float(val) > 0 else "color:#dc2626"
            except Exception:
                return ""
        def pass_color(val):
            return "color:#16a34a;font-weight:700" if val == "✅" else "color:#dc2626;font-weight:700"
        s = df.style
        existing_pct = [c for c in _PCT_COLS if c in df.columns]
        if existing_pct:
            s = s.map(pct_color, subset=existing_pct)
        for c in _PASS_COLS:
            if c in df.columns:
                s = s.map(pass_color, subset=[c])
        return s

    ftab1, ftab2 = st.tabs(["✅ Passed Both Filters", "📋 All Screened"])

    with ftab1:
        if not filtered:
            st.info("No stocks passed both filters.")
        else:
            def _score(d):
                vs_ema = d.get("vs_ema200") or 0
                ret_3m = d.get("ret_3m")    or 0
                ret_2y = d.get("ret_2y")    or 0
                g1     = d.get("g1")        or 0
                g2     = d.get("g2")        or 0
                pe     = d.get("pe")        or 99
                mcap   = d.get("mcap_cr")   or 0

                # Short-term: price above 200 EMA, recent momentum, earnings acceleration
                ss  = 0
                ss += 2 if vs_ema > 0  else 0
                ss += 1 if ret_3m > 0  else 0
                ss += 1 if ret_3m > 10 else 0
                ss += 1 if g1 > g2     else 0
                ss += 1 if g1 > 20     else 0
                ss += 1 if pe < 25     else (-1 if pe >= 35 else 0)

                # Long-term: consistent high growth, fair valuation, proven track record
                ls  = 0
                ls += 3 if (g1 > 15 and g2 > 15) else (2 if (g1 > 10 and g2 > 10) else 0)
                ls += 1 if g1 > g2     else 0
                ls += 2 if pe < 20     else (1 if pe < 30 else 0)
                ls += 1 if ret_2y > 20 else 0
                ls += 1 if mcap > 1000 else 0

                sl = "🟢 Strong" if ss >= 5 else ("🟡 Likely"  if ss >= 3 else "⚪ Neutral")
                ll = "🟢 Strong" if ls >= 5 else ("🟡 Good"    if ls >= 3 else "⚪ Average")
                return ss, ls, sl, ll

            scored = [(d, *_score(d)) for d in filtered]

            # ── Top picks summary ─────────────────────────────────────────────
            st_top = sorted(scored, key=lambda x: x[1], reverse=True)[:5]
            lt_top = sorted(scored, key=lambda x: x[2], reverse=True)[:5]

            col_st, col_lt = st.columns(2)
            with col_st:
                st.markdown(
                    '<div style="background:#eff6ff;border-left:4px solid #3b82f6;'
                    'padding:10px 14px;border-radius:6px;margin-bottom:8px">'
                    '<b style="color:#1e40af">📈 Short-Term Picks &nbsp;·&nbsp; 3–4 months</b></div>',
                    unsafe_allow_html=True
                )
                for d, ss, ls, sl, ll in st_top:
                    if ss >= 3:
                        r3 = f"{d.get('ret_3m',0):+.1f}%" if d.get('ret_3m') is not None else "—"
                        ema = f"EMA {d.get('vs_ema200',0):+.1f}%" if d.get('vs_ema200') is not None else ""
                        st.markdown(
                            f"**{d['symbol']}** &nbsp;{sl}&nbsp; "
                            f"<span style='color:#64748b;font-size:0.82rem'>"
                            f"PE {d['pe']} · 3M {r3} · {ema}</span>",
                            unsafe_allow_html=True
                        )

            with col_lt:
                st.markdown(
                    '<div style="background:#f0fdf4;border-left:4px solid #22c55e;'
                    'padding:10px 14px;border-radius:6px;margin-bottom:8px">'
                    '<b style="color:#166534">🏦 Long-Term Picks &nbsp;·&nbsp; 1+ year</b></div>',
                    unsafe_allow_html=True
                )
                for d, ss, ls, sl, ll in lt_top:
                    if ls >= 3:
                        g1v = f"{d.get('g1',0):+.1f}%" if d.get('g1') is not None else "—"
                        g2v = f"{d.get('g2',0):+.1f}%" if d.get('g2') is not None else "—"
                        st.markdown(
                            f"**{d['symbol']}** &nbsp;{ll}&nbsp; "
                            f"<span style='color:#64748b;font-size:0.82rem'>"
                            f"PE {d['pe']} · Growth Y1 {g1v} Y2 {g2v}</span>",
                            unsafe_allow_html=True
                        )

            st.divider()

            # ── Full table with signal columns ────────────────────────────────
            score_map = {d["symbol"]: _score(d) for d in filtered}
            df_pass   = _build_df(filtered).drop(columns=["PE < 40", "Profit ↑"])
            df_pass.insert(1, "ST Signal", df_pass["Symbol"].map(lambda s: score_map.get(s, (0,0,"⚪","⚪"))[2]))
            df_pass.insert(2, "LT Signal", df_pass["Symbol"].map(lambda s: score_map.get(s, (0,0,"⚪","⚪"))[3]))
            df_pass["_ss"] = df_pass["Symbol"].map(lambda s: score_map.get(s, (0,0,"⚪","⚪"))[0])
            df_pass = df_pass.sort_values("_ss", ascending=False).drop(columns=["_ss"])

            def _style_pass(df):
                def pct_color(val):
                    try: return "color:#16a34a;font-weight:600" if float(val) > 0 else "color:#dc2626"
                    except: return ""
                def sig_color(val):
                    v = str(val)
                    if "🟢" in v: return "color:#166534;font-weight:700;background-color:#dcfce7"
                    if "🟡" in v: return "color:#854d0e;font-weight:600;background-color:#fef9c3"
                    return "color:#94a3b8"
                s = df.style
                existing_pct = [c for c in _PCT_COLS if c in df.columns]
                if existing_pct:
                    s = s.map(pct_color, subset=existing_pct)
                for c in ["ST Signal", "LT Signal"]:
                    if c in df.columns:
                        s = s.map(sig_color, subset=[c])
                return s

            col_cfg = dict(_COL_CFG)
            st.dataframe(
                _style_pass(df_pass),
                use_container_width=True,
                hide_index=True,
                height=min(600, 38 + len(df_pass) * 35),
                column_config=col_cfg,
            )

    with ftab2:
        df_all = _build_df(all_data)
        st.dataframe(
            _style(df_all),
            use_container_width=True,
            hide_index=True,
            height=min(700, 38 + len(df_all) * 35),
            column_config=_COL_CFG,
        )

    st.markdown("</div>", unsafe_allow_html=True)


tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs([
    "📋 F&O Stocks",
    "🔮 Probable Upside",
    "🎯 Support Entry",
    "🔲 Consolidation",
    "📊 Backtest",
    "🏭 Industry",
    "📅 History",
    "🔬 Fundamental",
])

with tab1:
    _fno_tab()

with tab2:
    _upside_tab()

with tab3:
    _support_tab()

with tab4:
    _consol_tab()

with tab5:
    _backtest_tab()

with tab6:
    _industry_tab()

with tab7:
    _history_tab()

with tab8:
    _fundamental_tab()
