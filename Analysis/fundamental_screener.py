"""
Fundamental Screener — Profit Growth + PE < 40
Fetches PE ratio and yearly net profit for NSE stocks via yfinance.
Filters: PE < 40 AND net profit increasing for at least 2 consecutive years.
Output: exports/fundamental_screener_YYYYMMDD.xlsx
Run: python3 fundamental_screener.py
Expected time: ~10-15 minutes for 350+ stocks.
"""

import time
import datetime
import os

STOCKS = [
    "AARON", "ACMESOLAR", "ACUITAS", "ACUTAAS", "AETHER", "AFIL",
    "AGI", "AKUMS", "ALICON", "ALLDIGI", "ALKALI", "ALKYLAMINE", "ALUFLUOR", "AMAL",
    "ANANTRAJ", "ANUHPHR", "APCOTEXIND", "ARVSMART", "ASIANENE", "ASTEC", "ASTRAMICRO",
    "ATULAUTO", "ATLANTAELE", "AURIONPRO", "AUROLAB", "AVALON", "AVANTEL", "AVANTIFEED",
    "AVTNPL", "AXISCADES", "AZAD", "ABDL", "ABCAPITAL", "A1L",
    "BALAMINES", "BALKRISIND", "BANSALWIRE", "BALUFORGE", "BELRISE", "BEPL", "BETA",
    "BIGBLOC", "BHARATRAS", "BHARATSE", "BLEL", "BLUECLOUDS", "BLUESTONE", "BLUEJET",
    "BBOX", "BOROLTD", "BRPL", "BROOKS",
    "CAMLINFINE", "CAMS", "CAPLIPOINT", "CARRARO", "CEIGALL", "CEMPRO", "CENTENKA",
    "CEWATER", "CGCL", "CGPOWER", "CHEMCON", "CHOICEIN", "CIEINDIA", "CLEAN", "CMRGREEN",
    "COHANCE", "CONCOR", "CORDELIA", "CORONA", "CPPLUS", "CPL", "CRSTCHM", "CYIENTDLM",
    "DAAWAT", "DATAMATICS", "DCMSRIND", "DCXINDIA", "DEEPAKFERT", "DEEPINDS", "DEEDEV",
    "DHOOTTRANS", "DIAMONDYD", "DIACABS", "DIFFNKG", "DIVGIITTS", "DLTNCBL", "DSSL", "DYCL",
    "E2E", "EBGNG", "EIEL", "ELECON", "EMCURE", "EMSLIMITED", "EMMVEE", "EMIL", "EMUDHRA",
    "ENDURANCE", "ENTERO", "EPIGRAL", "EPACKPEB", "EQUITASBNK", "ERIS", "EXICOM", "EXPLEOSOL",
    "FABTECH", "FAIRCHEMOR", "FCL", "FILATEX", "FINCABLES", "FINEORG", "FORTIS", "FREDUN", "FRONTSP",
    "GABRIEL", "GAEL", "GALAXYSURF", "GANDHAR", "GANESHBE", "GEE", "GGAUTO", "GHVINFRA",
    "GKENERGY", "GLOBUSSPR", "GMBREW", "GNA", "GOACARBON", "GODAVARIB", "GOPAL", "GOODLUCK",
    "GOKULAGRO", "GPTHEALTH", "GRAVITA", "GREENLAM", "GREAVESCOT", "GULPOLY", "GUJTHEM",
    "GVT&D", "GVPIL",
    "HAPPYFORGE", "HBLENGINE", "HEROMOTOCO", "HIGHENE", "HIKAL", "HMAAGRO", "HONASA", "HSCL",
    "IGARASHI", "IDEAFORGE", "IFBAGRO", "IIFLCAPS", "INDIGOPNTS", "INDOCO", "INDOBORAX",
    "INDOAMIN", "INOXGREEN", "INNOVACAP", "INTERARCH", "INDIAGLYCO", "IPL", "ISGEC", "IOLCP",
    "JAYKAY", "JAGSNPHARM", "JASH", "JAYBARMARU", "JGCHEM", "JNKINDIA", "JYOCNC",
    "KALIND", "KEI", "KERNEX", "KPL", "KFINTECH", "KRN", "KRISHANA", "KROSS", "KSHINTL", "KSB", "KUSUMGAR",
    "LASERPOWER", "LAURUSLABS", "LXCHEM", "LOTUSDEV", "LORDSCHLO", "LUMINO",
    "MACPOWER", "MANBA", "MANALIPETC", "MANINDS", "MARINE", "MARSONS", "MAYURUNIQ", "MBEL",
    "MBAPL", "MCCHRLS-B", "MEIL", "MENONBE", "MGEL", "MILKYMIST", "MINDACORP", "MITSU",
    "MMP", "MODINSULAT", "MODISONLTD", "MOTHERSON", "MUFIN",
    "NACLIND", "NAUKRI", "NAVKARCORP", "NEOGEN", "NELCAST", "NESCO", "NGIL", "NGLFINE",
    "NIBE", "NINSYS", "NITINSPIN", "NMDC", "NOCIL", "NOVELIX", "NSE",
    "OCCLLTD", "OMNI", "ONWARDTEC", "ORIBEVER", "ORIENTTECH", "OSWALPUMPS", "OXYGENTAPH",
    "PACEDIGITK", "PAR", "PARAGMILK", "PARADEEP", "PARAS", "PARKHOSPS", "PAISALO",
    "PAUSHAKLTD", "PAYTM", "PAVNAIND", "PCBL", "PGEL", "PGIL", "PINELABS", "PITTIENG",
    "PLAZACABLE", "POCL", "POLYPLEX", "POPVEH", "POWERMECH", "POWERICA", "PPAP",
    "PRASOLCHEM", "PRECWIRE", "PREMIERPOL", "PRINCEPIPE", "PRICOLLTD", "PRIVISCL",
    "PRITIKAUTO", "PSPPROJECT", "PURPLEFIN", "PYRAMID",
    "QPOWER",
    "RADICO", "RAIN", "RAINBOW", "RAJRATAN", "RAMRAT", "RATNAVEER", "RBLBANK", "REFEX",
    "RELTD", "RITESHIN", "RKFORGE", "RML", "RMC", "RPEL", "RPGLIFE", "ROTO", "ROSSARI",
    "ROSSTECH", "RRKABEL", "RUBICON",
    "SAKAR", "SAILIFE", "SAATVIKGL", "SAGILITY", "SANGAMIND", "SANDHAR", "SANGHVIMOV",
    "SANSERA", "SBC", "SBCL", "SBIFUNDS", "SCODATUBES", "SCHNEIDER", "SEDEMAC", "SEJALLTD",
    "SENCO", "SENORES", "SERVOTECH", "SETL", "SFL", "SHADOWFAX", "SHALPAINTS", "SHAILY",
    "SHAKTIPUMP", "SHARDAMOTR", "SHARDACROP", "SHILPAMED", "SHIPROCKET", "SHIRAS",
    "SHRIPISTON", "SHRJAGP", "SIGACHI", "SIGMAADV", "SIGNPOST", "SIKA", "SKIPPER",
    "SKMEGGPROD", "SMLMAH", "SOLARA", "SOMANYCERA", "SONACOMS", "SOTL", "SPARC",
    "STALLION", "SUDEEPPHRM", "SUDARSCHEM", "SUNDRMFAST", "SUNDRMBRAK", "SUNFLAG",
    "SUPRIYA", "SUREST", "SUVEN", "SWIGGY", "SWSOLAR", "SYNCOMF", "SYRMA",
    "TAALTECH", "TALBROAUTO", "TARIL", "TATVA", "TATACOMM", "TDPOWERSYS", "TEGA", "TEMBO",
    "THERMAX", "THEJO", "THOMASCOTT", "THYROCARE", "TI", "TINNARUBR", "TIPSMUSIC",
    "TITANBIO", "TTML", "TRANSRAILL", "TRUALT", "TVSSRICHAK",
    "UNICHEMLAB", "UNIVCABLES", "UNIVASTU", "UNIPARTS",
    "VAML", "VARROC", "VENUSPIPES", "VENUSREM", "VIDYAWIRES", "VGUARD", "VIDHIING",
    "VIKRAN", "VINATIORGA", "VISL", "VISTARAMAR", "VIMTALABS", "VMART", "V2RETAIL", "VINYLINDIA",
    "WAAREERTL", "WALCHANNAG", "WAAREEENER", "WPIL", "WEL",
    "XTGLOBAL",
    "YASHO", "YATHARTH",
    "ZENTEC", "ZFSTEERING",
]

PE_LIMIT      = 40
SLEEP_BETWEEN = 0.4   # seconds between each ticker to avoid rate limiting


def fetch_fundamentals(symbol: str):
    import yfinance as yf

    ticker_sym = f"{symbol}.NS"
    try:
        tkr  = yf.Ticker(ticker_sym)
        info = tkr.info

        # Skip if no meaningful data returned (yfinance returns a near-empty dict for unknown symbols)
        if not info or info.get("regularMarketPrice") is None and info.get("currentPrice") is None:
            return None

        pe     = info.get("trailingPE")
        price  = info.get("currentPrice") or info.get("regularMarketPrice")
        mcap   = info.get("marketCap")
        name   = info.get("longName") or info.get("shortName") or symbol
        sector = info.get("sector", "N/A")

        # Annual income statement — columns are dates (newest first)
        stmt = tkr.income_stmt
        if stmt is None or stmt.empty:
            return None

        net_income_row = None
        for idx in stmt.index:
            if "Net Income" in str(idx):
                net_income_row = stmt.loc[idx]
                break

        if net_income_row is None or len(net_income_row) < 3:
            return None

        # Values in INR; convert to Crores (÷ 1e7)
        values = [v for v in net_income_row.values if v is not None]
        if len(values) < 3:
            return None

        y1 = float(values[0]) / 1e7   # most recent year
        y2 = float(values[1]) / 1e7
        y3 = float(values[2]) / 1e7
        y4 = float(values[3]) / 1e7 if len(values) >= 4 else None

        g1 = round((y1 - y2) / abs(y2) * 100, 1) if y2 != 0 else None
        g2 = round((y2 - y3) / abs(y3) * 100, 1) if y3 != 0 else None

        # 200 EMA + 1Y/2Y/3M returns — download 2y history
        vs_ema200 = ret_1y = ret_2y = ret_3m = None
        try:
            hist = tkr.history(period="2y")
            if hist is not None and len(hist) >= 50:
                close = hist["Close"]
                ema200 = close.ewm(span=200, adjust=False).mean().iloc[-1]
                cur    = close.iloc[-1]
                if ema200 and cur:
                    vs_ema200 = round((cur - ema200) / ema200 * 100, 1)
                # 3M return: price ~63 trading days ago
                if len(close) >= 63:
                    p3m = close.iloc[-63]
                    ret_3m = round((cur - p3m) / p3m * 100, 1) if p3m else None
                # 1Y return: price ~252 trading days ago
                if len(close) >= 252:
                    p1y = close.iloc[-252]
                    ret_1y = round((cur - p1y) / p1y * 100, 1) if p1y else None
                # 2Y return: price ~504 trading days ago (or earliest available)
                idx_2y = max(0, len(close) - 504)
                p2y = close.iloc[idx_2y]
                ret_2y = round((cur - p2y) / p2y * 100, 1) if p2y else None
        except Exception:
            pass

        return {
            "symbol":    symbol,
            "name":      name,
            "sector":    sector,
            "price":     round(price, 2) if price else None,
            "pe":        round(pe, 1)    if pe    else None,
            "mcap_cr":   round(mcap / 1e7, 1) if mcap else None,
            "y1": round(y1, 2),
            "y2": round(y2, 2),
            "y3": round(y3, 2),
            "y4": round(y4, 2) if y4 is not None else None,
            "g1": g1,        # Y2→Y1 growth %
            "g2": g2,        # Y3→Y2 growth %
            "vs_ema200": vs_ema200,
            "ret_1y":    ret_1y,
            "ret_2y":    ret_2y,
            "ret_3m":    ret_3m,
        }

    except Exception:
        return None


def passes_filters(d: dict):
    """Returns (pe_pass, profit_pass)."""
    pe_pass = d["pe"] is not None and d["pe"] < PE_LIMIT

    # Profit growing: Y1 > Y2 > Y3, all positive
    profit_pass = (
        d["y1"] is not None and d["y2"] is not None and d["y3"] is not None
        and d["y1"] > 0 and d["y2"] > 0 and d["y3"] > 0
        and d["y1"] > d["y2"] > d["y3"]
    )
    return pe_pass, profit_pass


def write_excel(filtered: list, all_results: list, not_found: list, path: str):
    from openpyxl import Workbook
    from openpyxl.styles import PatternFill, Font, Alignment, Border, Side

    def thin_border():
        s = Side(style="thin", color="D1D5DB")
        return Border(left=s, right=s, top=s, bottom=s)

    def hdr_cell(cell, value):
        cell.value = value
        cell.fill      = PatternFill("solid", fgColor="1D4ED8")
        cell.font      = Font(color="FFFFFF", bold=True, size=10, name="Calibri")
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border    = thin_border()

    def data_cell(cell, value, bg="FFFFFF", bold=False, align="center", color="1F2937"):
        cell.value     = value
        cell.fill      = PatternFill("solid", fgColor=bg)
        cell.font      = Font(color=color, bold=bold, size=10, name="Calibri")
        cell.alignment = Alignment(horizontal=align, vertical="center")
        cell.border    = thin_border()

    HEADERS = [
        "Symbol", "Company Name", "Sector", "Price (₹)", "PE Ratio",
        "Net Profit Y1 (Cr)", "Net Profit Y2 (Cr)", "Net Profit Y3 (Cr)", "Net Profit Y4 (Cr)",
        "Growth Y2→Y1 %", "Growth Y3→Y2 %", "vs 200 EMA %",
        "1Y Return %", "2Y Return %", "3M Return %", "Mkt Cap (Cr)",
        "PE < 40", "Profit Growing",
    ]

    wb = Workbook()
    wb.remove(wb.active)

    for sheet_name, rows in [("Filtered Stocks", filtered), ("All Screened", all_results)]:
        ws = wb.create_sheet(sheet_name)
        ws.freeze_panes = "A2"
        ws.row_dimensions[1].height = 36

        for ci, h in enumerate(HEADERS, 1):
            hdr_cell(ws.cell(row=1, column=ci), h)

        for ri, d in enumerate(rows, 2):
            pe_pass, profit_pass = passes_filters(d)
            row_bg = "EFF6FF" if ri % 2 == 0 else "FFFFFF"

            vals = [
                d["symbol"], d["name"], d["sector"],
                d["price"], d["pe"],
                d["y1"], d["y2"], d["y3"], d["y4"],
                d["g1"], d["g2"], d.get("vs_ema200"),
                d.get("ret_1y"), d.get("ret_2y"), d.get("ret_3m"), d["mcap_cr"],
                "✅" if pe_pass else "❌",
                "✅" if profit_pass else "❌",
            ]

            for ci, val in enumerate(vals, 1):
                cell = ws.cell(row=ri, column=ci)
                align = "left" if ci in (1, 2, 3) else "center"

                # Columns 10-15: %, EMA, 1Y, 2Y, 3M — green/red tint
                if ci in (10, 11, 12, 13, 14, 15) and isinstance(val, (int, float)):
                    bg = "DCFCE7" if val > 0 else "FEE2E2"
                # Pass/fail columns
                elif ci == 17:
                    bg = "DCFCE7" if val == "✅" else "FEE2E2"
                elif ci == 18:
                    bg = "DCFCE7" if val == "✅" else "FEE2E2"
                else:
                    bg = row_bg

                data_cell(cell, val, bg=bg, align=align)
                ws.row_dimensions[ri].height = 20

                # Number formats
                if ci == 4 and val is not None:
                    cell.number_format = "#,##0.00"
                elif ci == 5 and val is not None:
                    cell.number_format = "0.0"
                elif ci in (6, 7, 8, 9, 16) and val is not None:
                    cell.number_format = "#,##0.00"
                elif ci in (10, 11, 12, 13, 14, 15) and val is not None:
                    cell.number_format = "0.0"

        # Auto-fit columns
        col_widths = [10, 32, 22, 11, 10, 16, 16, 16, 16, 14, 14, 13, 12, 12, 12, 14, 10, 14]
        for ci, w in enumerate(col_widths, 1):
            from openpyxl.utils import get_column_letter
            ws.column_dimensions[get_column_letter(ci)].width = w

    # Not Found sheet
    if not_found:
        ws3 = wb.create_sheet("Not Found")
        hdr_cell(ws3.cell(row=1, column=1), "Symbol")
        hdr_cell(ws3.cell(row=1, column=2), "Reason")
        ws3.column_dimensions["A"].width = 16
        ws3.column_dimensions["B"].width = 40
        for ri, sym in enumerate(not_found, 2):
            data_cell(ws3.cell(row=ri, column=1), sym, align="left")
            data_cell(ws3.cell(row=ri, column=2), "No data on Yahoo Finance / NSE", align="left")
            ws3.row_dimensions[ri].height = 20

    # Summary sheet
    ws_sum = wb.create_sheet("Summary", 0)
    ws_sum.column_dimensions["A"].width = 30
    ws_sum.column_dimensions["B"].width = 16
    summary_rows = [
        ("Run Date", datetime.date.today().strftime("%d-%b-%Y")),
        ("Total Stocks Checked", len(STOCKS)),
        ("Data Fetched", len(all_results)),
        ("Not Found / No Data", len(not_found)),
        ("PE < 40 (passed)", sum(1 for d in all_results if passes_filters(d)[0])),
        ("Profit Growing (passed)", sum(1 for d in all_results if passes_filters(d)[1])),
        ("Both Filters Passed", len(filtered)),
    ]
    hdr_cell(ws_sum.cell(row=1, column=1), "Metric")
    hdr_cell(ws_sum.cell(row=1, column=2), "Value")
    for ri, (label, val) in enumerate(summary_rows, 2):
        data_cell(ws_sum.cell(row=ri, column=1), label, align="left", bold=True)
        data_cell(ws_sum.cell(row=ri, column=2), val, align="center")
        ws_sum.row_dimensions[ri].height = 22
    ws_sum.row_dimensions[1].height = 32

    wb.save(path)


def main():
    total      = len(STOCKS)
    all_data   = []
    not_found  = []

    print(f"\n{'='*60}")
    print(f"  Fundamental Screener — {total} stocks")
    print(f"  Filters: PE < {PE_LIMIT}  |  Profit growing 2 consecutive years")
    print(f"  Est. time: {total * (SLEEP_BETWEEN + 1.5) / 60:.0f}–{total * (SLEEP_BETWEEN + 2.5) / 60:.0f} minutes")
    print(f"{'='*60}\n")

    for i, sym in enumerate(STOCKS, 1):
        print(f"[{i:>3}/{total}] Fetching {sym:<16}", end="", flush=True)
        result = fetch_fundamentals(sym)

        if result is None:
            not_found.append(sym)
            print("  ✗ no data")
        else:
            pe_pass, profit_pass = passes_filters(result)
            all_data.append(result)
            status = []
            if pe_pass:     status.append(f"PE={result['pe']}")
            if profit_pass: status.append("profit↑")
            print(f"  {'✓' if (pe_pass and profit_pass) else '·'}  {' | '.join(status) if status else ''}")

        time.sleep(SLEEP_BETWEEN)

    filtered = [d for d in all_data if all(passes_filters(d))]

    # Save Excel
    os.makedirs("exports", exist_ok=True)
    date_str  = datetime.date.today().strftime("%Y%m%d")
    out_path  = os.path.join("exports", f"fundamental_screener_{date_str}.xlsx")
    write_excel(filtered, all_data, not_found, out_path)

    print(f"\n{'='*60}")
    print(f"  Done.")
    print(f"  Stocks fetched   : {len(all_data)}")
    print(f"  Not found        : {len(not_found)}")
    print(f"  Passed both filters: {len(filtered)}")
    print(f"  Saved to: {out_path}")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    main()
