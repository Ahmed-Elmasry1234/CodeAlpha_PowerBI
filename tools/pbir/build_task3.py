import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pbir_lib import Page, write_report, apply_theme, patch_tmdl

proj_root = sys.argv[1]
report = os.path.join(proj_root, "Real_Estate_Trends.Report")
model = os.path.join(proj_root, "Real_Estate_Trends.SemanticModel", "definition")
K = "KPIs"
M = lambda n: ("m", K, n)
def H(col): return ("c", "Housing", col)
YEAR = H("Year")
METRO = H("Metro")
NAVY = "#14342B"
NOTOTAL = {"total": [{"properties": {"totals": {"expr": {"Literal": {"Value": "false"}}}}}]}
LABELS = {"labels": [{"properties": {"show": {"expr": {"Literal": {"Value": "true"}}}}}]}

def frame(title, sub):
    p = Page(title)
    p.text(0, 0, 1280, 52, "  " + sub, size=16, bold=True, fcolor="#FFFFFF", bg=NAVY)
    p.slicer(20, 62, 230, 50, "Metro", "Region", "Dropdown", sync="region", title="Region")
    p.slicer(264, 62, 300, 50, "Housing", "Metro", "Dropdown", sync="metro", title="Metro area")
    p.slicer(578, 62, 300, 50, "Housing", "Year", "Between", sync="year", title="Year")
    return p

def cards(p, items, y=124, h=98):
    n = len(items)
    w = int((1240 - (n - 1) * 12) / n)
    for i, (m, t) in enumerate(items):
        p.card(20 + i * (w + 12), y, w, h, m, title=t)

pages = []
# 1 overview
p = frame("Market overview", "US housing market overview - 30 largest metros, 2019-2025 (latest year in the selection)")
cards(p, [("Avg Home Value Latest", "Average home value"), ("Avg Monthly Rent Latest", "Average monthly rent"),
          ("Gross Rental Yield Latest %", "Gross rental yield"), ("Home Value YoY %", "Home value change, latest year"),
          ("Months of Supply Latest", "Months of supply")])
p.add("lineChart", 20, 234, 620, 200, {"Category": [YEAR], "Y": [M("Avg Home Value")]}, title="Average home value by year")
p.add("lineChart", 654, 234, 606, 200, {"Category": [YEAR], "Y": [M("Avg Monthly Rent")]}, title="Average monthly rent by year")
p.add("clusteredColumnChart", 20, 446, 1240, 260, {"Category": [METRO], "Y": [M("Home Value Change since 2019 %")]},
      title="Home value change since 2019, by metro (latest year in the selection)", sort=(M("Home Value Change since 2019 %"), "Descending"))
pages.append(p)

# 2 prices and yields
p = frame("Prices and rental yields", "Prices and gross rental yields by metro")
p.add("pivotTable", 20, 124, 620, 582, {"Rows": [METRO], "Columns": [YEAR], "Values": [M("Gross Rental Yield %")]},
      title="Gross rental yield by metro and year")
p.add("scatterChart", 654, 124, 606, 330, {"Category": [METRO], "X": [M("Avg Home Value Latest")],
                                           "Y": [M("Gross Rental Yield Latest %")], "Size": [M("Home Sales Latest")]},
      title="Home value vs gross rental yield (bubble = home sales)")
p.add("tableEx", 654, 468, 606, 238, {"Values": [METRO, M("Yield Rank"), M("Appreciation Rank"), M("Price to Annual Rent")]},
      title="Ranking (1 = highest yield / biggest price rise)", sort=(M("Yield Rank"), "Ascending"), objects=NOTOTAL)
pages.append(p)

# 3 demand and supply
p = frame("Demand and supply", "Demand and supply: sales, listings and months of supply")
p.add("clusteredColumnChart", 20, 124, 620, 282, {"Category": [YEAR], "Y": [M("Home Sales")]}, title="Home sales by year (transactions)", objects=LABELS)
p.add("lineChart", 654, 124, 606, 282, {"Category": [YEAR], "Y": [M("Months of Supply")]}, title="Months of supply by year")
p.add("clusteredBarChart", 20, 420, 620, 286, {"Category": [METRO], "Y": [M("Months of Supply Latest")]},
      title="Months of supply by metro (latest year)", sort=(M("Months of Supply Latest"), "Descending"))
p.add("clusteredColumnChart", 654, 420, 606, 242, {"Category": [YEAR], "Y": [M("Avg Active Listings")]}, title="Active for-sale listings (yearly average, all selected metros)")
p.text(654, 668, 606, 40, "Houston 2023, Detroit 2020 and Cincinnati 2022 have no sales count in the source and are left out of months of supply.",
       size=10, fcolor="#52606D")
pages.append(p)

# 4 economy
p = frame("Economic indicators", "Economic indicators and affordability")
p.add("lineChart", 20, 124, 620, 260, {"Category": [YEAR], "Y": [M("Mortgage Rate %"), M("Fed Funds Rate %")]},
      title="30-year mortgage rate and fed funds rate")
p.add("clusteredColumnChart", 654, 124, 606, 260, {"Category": [YEAR], "Y": [M("Avg Home Value")]}, title="Average home value")
p.card(20, 398, 296, 100, "Monthly Payment (20% down)", title="Monthly payment, 20% down, 30 years")
p.card(328, 398, 296, 100, "Payment to Rent Ratio", title="Payment divided by rent")
p.add("lineChart", 20, 512, 604, 194, {"Category": [YEAR], "Y": [M("Monthly Payment (20% down)"), M("Avg Monthly Rent")]},
      title="Monthly payment vs monthly rent")
p.add("tableEx", 654, 398, 606, 308, {"Values": [YEAR, M("CPI Index"), M("Unemployment Rate %"),
                                                 M("Housing Starts (thousands)"), M("US Median Sales Price")]},
      title="US indicators (FRED, yearly averages)", objects=NOTOTAL)
pages.append(p)

# 5 map
p = frame("Map", "Where are the high-yield and high-price metros?")
p.add("scatterChart", 20, 124, 760, 540, {"Category": [("c", "Metro", "Metro")], "Size": [M("Avg Home Value Latest")],
                                          "X": [("a", "Metro", "Longitude")], "Y": [("a", "Metro", "Latitude")]},
      title="Metro areas by location (east-west vs north-south; bubble = average home value)",
      objects={"categoryLabels": [{"properties": {"show": {"expr": {"Literal": {"Value": "true"}}}}}]})
p.text(20, 668, 760, 40, "Power BI map visuals are switched off in this account, so locations are drawn as a longitude / latitude scatter. "
       "With maps enabled you can swap this visual for a Map.", size=10, fcolor="#52606D")
p.add("clusteredBarChart", 794, 124, 466, 250, {"Category": [("c", "Metro", "Region")], "Y": [M("Gross Rental Yield Latest %")]},
      title="Gross rental yield by region", objects=LABELS)
p.add("tableEx", 794, 388, 466, 318, {"Values": [METRO, M("Avg Home Value Latest"), M("Gross Rental Yield Latest %"), M("Home Value YoY %")]},
      title="Metro table", sort=(M("Gross Rental Yield Latest %"), "Descending"), objects=NOTOTAL)
pages.append(p)

theme = {"name": "CodeAlphaRealEstate",
         "dataColors": ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9", "#7A7A7A", "#F0E442"],
         "background": "#FFFFFF", "foreground": "#1F2933", "tableAccent": "#0072B2",
         "textClasses": {"title": {"fontFace": "Segoe UI Semibold", "fontSize": 12},
                         "callout": {"fontFace": "Segoe UI Semibold", "fontSize": 24},
                         "label": {"fontFace": "Segoe UI", "fontSize": 10}}}
write_report(report, pages)
apply_theme(report, "CodeAlphaRealEstate", theme)
patch_tmdl(model, [(r"%$", "0.0%"), (r"Rank$", "0"), (r"Months", "0.0"), (r"Ratio|to Annual", "0.00"), (r"CPI", "0.0"),
                   (r"Value|Rent|Payment|Price", "$#,0"), (r".*", "#,0")],
           hide_columns=("x",),
           data_cat={("Metro", "Latitude"): "Latitude", ("Metro", "Longitude"): "Longitude"})
print("pages:", len(pages), "visuals:", sum(len(x.visuals) for x in pages))
