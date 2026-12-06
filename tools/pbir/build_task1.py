import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pbir_lib import Page, write_report, apply_theme, patch_tmdl

proj_root = sys.argv[1]            # folder that holds Financial_Health.Report / .SemanticModel
report = os.path.join(proj_root, "Financial_Health.Report")
model = os.path.join(proj_root, "Financial_Health.SemanticModel", "definition")

K = "KPIs"
M = lambda n, d=None: ("m", K, n, d) if d else ("m", K, n)
FY = ("c", "Fin", "FiscalYear")
CO = ("c", "Fin", "Company")
NAVY = "#12263F"


def frame(title, subtitle):
    p = Page(title)
    p.text(0, 0, 1280, 52, "  " + subtitle, size=16, bold=True, fcolor="#FFFFFF", bg=NAVY)
    p.slicer(20, 62, 230, 50, "Fin", "Company", "Dropdown", sync="company", title="Company")
    p.slicer(264, 62, 330, 50, "Fin", "FiscalYear", "Between", sync="year", title="Fiscal year")
    return p


pages = []

# ---------------- Page 1: Overview
p = frame("Overview", "Financial health overview - Nike, Costco, Target, Hershey (US$ millions, FY2018-FY2025)")
for i, (m, t) in enumerate([("Revenue", "Revenue"), ("Net Income", "Net income"),
                            ("Net Profit Margin %", "Net margin"), ("Free Cash Flow", "Free cash flow"),
                            ("Current Ratio", "Current ratio"), ("ROE %", "Return on equity")]):
    p.card(20 + i * 207, 124, 195, 98, m, title=t)
p.add("lineChart", 20, 234, 620, 226, {"Category": [FY], "Y": [M("Revenue")], "Series": [CO]},
      title="Revenue by fiscal year")
p.add("clusteredColumnChart", 654, 234, 606, 226, {"Category": [CO], "Y": [M("Net Profit Margin %")]},
      title="Net profit margin by company", sort=(("m", K, "Net Profit Margin %"), "Descending"),
      objects={"labels": [{"properties": {"show": {"expr": {"Literal": {"Value": "true"}}}}}]})
p.add("tableEx", 20, 474, 1240, 232,
      {"Values": [CO, M("Revenue"), M("Revenue CAGR %"), M("Net Profit Margin %"), M("ROE %"),
                  M("Liabilities to Equity"), M("Margin Status"), M("Liquidity Status")]},
      title="Scorecard (selected years)")
pages.append(p)

# ---------------- Page 2: Income statement and profitability
p = frame("Income statement", "Income statement and profitability")
p.add("pivotTable", 20, 124, 700, 582,
      {"Rows": [CO, FY], "Values": [M("Revenue"), M("Cost of Revenue"), M("Gross Profit"),
                                    M("Pretax Income"), M("Income Tax"), M("Net Income")]},
      title="Income statement (US$ millions)")
p.add("lineChart", 734, 124, 526, 186, {"Category": [FY], "Y": [M("Gross Margin %")], "Series": [CO]},
      title="Gross margin")
p.add("lineChart", 734, 320, 526, 186, {"Category": [FY], "Y": [M("Net Profit Margin %")], "Series": [CO]},
      title="Net profit margin")
p.add("clusteredColumnChart", 734, 516, 526, 190, {"Category": [FY], "Y": [M("Revenue YoY %")], "Series": [CO]},
      title="Revenue growth year on year")
pages.append(p)

# ---------------- Page 3: Balance sheet and liquidity
p = frame("Balance sheet", "Balance sheet, liquidity and leverage")
p.add("clusteredColumnChart", 20, 124, 620, 282,
      {"Category": [FY], "Y": [M("Total Assets"), M("Total Liabilities"), M("Equity")]},
      title="Assets, liabilities and equity (US$ millions)")
p.add("lineChart", 654, 124, 606, 282, {"Category": [FY], "Y": [M("Current Ratio"), M("Cash Ratio")]},
      title="Liquidity: current ratio and cash ratio")
p.add("lineChart", 20, 420, 620, 244, {"Category": [FY], "Y": [M("Liabilities to Equity")], "Series": [CO]},
      title="Liabilities to equity")
p.add("tableEx", 654, 420, 606, 244,
      {"Values": [CO, M("ROE %"), M("ROA %"), M("Asset Turnover"), M("Liabilities to Assets %")]},
      title="Returns and leverage")
p.text(20, 672, 1240, 40,
       "Nike and Target do not report total liabilities as one item; it is derived as total assets minus equity.",
       size=10, fcolor="#52606D")
pages.append(p)

# ---------------- Page 4: Cash flow
p = frame("Cash flow", "Cash flow: operating, investing, financing and free cash flow")
p.add("clusteredColumnChart", 20, 124, 620, 282,
      {"Category": [FY], "Y": [M("Operating Cash Flow"), M("Investing Cash Flow"), M("Financing Cash Flow")]},
      title="Cash flow by activity (US$ millions)")
p.add("lineChart", 654, 124, 606, 282, {"Category": [FY], "Y": [M("Free Cash Flow")], "Series": [CO]},
      title="Free cash flow")
p.add("lineChart", 20, 420, 620, 286, {"Category": [FY], "Y": [M("FCF Margin %")], "Series": [CO]},
      title="Free cash flow margin")
p.card(654, 420, 296, 100, "Cash Conversion", title="Cash conversion (operating cash flow / net income)")
p.card(964, 420, 296, 100, "Net Change in Cash", title="Net change in cash")
p.add("tableEx", 654, 532, 606, 174, {"Values": [CO, M("Capex"), M("Free Cash Flow"), M("Cash Conversion")]},
      title="Capital spending and cash conversion")
pages.append(p)

# ---------------- Page 5: Forecast and budget
p = Page("Forecast and budget")
p.text(0, 0, 1280, 52, "  Forecast and budget: what-if for the next fiscal year", size=16, bold=True,
       fcolor="#FFFFFF", bg=NAVY)
p.slicer(20, 62, 230, 50, "Fin", "Company", "Dropdown", sync="company", title="Company")
p.slicer(264, 62, 330, 50, "Growth Assumption", "Value", "Between", title="Revenue growth assumption")
p.slicer(608, 62, 330, 50, "Margin Assumption", "Value", "Between", title="Change in net margin")
for i, (m, t) in enumerate([("Revenue Latest", "Latest fiscal year revenue"),
                            ("Budget Revenue Next Year", "Budget revenue next year"),
                            ("Budget vs Latest Revenue", "Budget minus latest"),
                            ("Budget Net Income Next Year", "Budget net income next year")]):
    p.card(20 + i * 312, 124, 300, 100, m, title=t)
p.add("lineChart", 20, 238, 760, 468, {"Category": [FY], "Y": [M("Revenue")], "Series": [CO]},
      title="Revenue trend (add the Forecast from the Analytics pane)")
p.add("clusteredColumnChart", 794, 238, 466, 320,
      {"Category": [CO], "Y": [M("Revenue Latest"), M("Budget Revenue Next Year")]},
      title="Latest revenue vs budget")
p.text(794, 570, 466, 136,
       "How to read: pick a company, set a growth rate and a margin change. The budget cards show next "
       "year's revenue and net income. The forecast is a simple statistical trend on eight yearly points "
       "and is a demonstration, not advice.", size=11, fcolor="#52606D")
pages.append(p)

theme = {"name": "CodeAlphaFinance",
         "dataColors": ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9", "#7A7A7A", "#F0E442"],
         "background": "#FFFFFF", "foreground": "#1F2933", "tableAccent": "#0072B2",
         "textClasses": {"title": {"fontFace": "Segoe UI Semibold", "fontSize": 12},
                         "callout": {"fontFace": "Segoe UI Semibold", "fontSize": 24},
                         "label": {"fontFace": "Segoe UI", "fontSize": 10}}}

write_report(report, pages)
apply_theme(report, "CodeAlphaFinance", theme)
patch_tmdl(model,
           [(r"%$", "0.0%"), (r"Ratio$|Conversion$|Turnover$|to Equity$", "0.00"),
            (r"Assumption Value$", "0.0%"),
            (r"Status$", "General")] +
           [(r".*", "#,0")],
           hide_columns=("x",),
           column_formats={("Fin", "FiscalYear"): "none"})
print("pages:", len(pages), "visuals:", sum(len(x.visuals) for x in pages))
