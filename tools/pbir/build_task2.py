import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pbir_lib import Page, write_report, apply_theme, patch_tmdl

proj_root = sys.argv[1]
report = os.path.join(proj_root, "HR_Analytics.Report")
model = os.path.join(proj_root, "HR_Analytics.SemanticModel", "definition")
K = "KPIs"
M = lambda n: ("m", K, n)
def C(col): return ("c", "HR", col)
NAVY = "#1B2A41"
LABELS = {"labels": [{"properties": {"show": {"expr": {"Literal": {"Value": "true"}}}}}]}

def frame(title, sub):
    p = Page(title)
    p.text(0, 0, 1280, 52, "  " + sub, size=16, bold=True, fcolor="#FFFFFF", bg=NAVY)
    p.slicer(20, 62, 260, 50, "HR", "Department", "Dropdown", sync="dept", title="Department")
    p.slicer(294, 62, 300, 50, "HR", "JobRole", "Dropdown", sync="role", title="Job role")
    return p

def cards(p, items, y=124, h=98, n=None):
    n = n or len(items)
    w = int((1240 - (n - 1) * 12) / n)
    for i, (m, t) in enumerate(items):
        p.card(20 + i * (w + 12), y, w, h, m, title=t)

pages = []
# 1 overview
p = frame("Turnover overview", "Employee turnover overview (1,470 employees, IBM HR Analytics data)")
cards(p, [("Employees", "Employees"), ("Leavers", "Employees who left"), ("Attrition Rate %", "Attrition rate"),
          ("Avg Tenure Years", "Average years at company"), ("Avg Monthly Income", "Average monthly income"),
          ("Satisfaction Index", "Satisfaction index (1-4)")])
p.add("clusteredBarChart", 20, 234, 400, 226, {"Category": [C("Department")], "Y": [M("Attrition Rate %")]},
      title="Attrition rate by department", sort=(M("Attrition Rate %"), "Descending"), objects=LABELS)
p.add("clusteredBarChart", 434, 234, 440, 472, {"Category": [C("JobRole")], "Y": [M("Attrition Rate %")]},
      title="Attrition rate by job role", sort=(M("Attrition Rate %"), "Descending"), objects=LABELS)
p.add("donutChart", 888, 234, 372, 226, {"Category": [C("Attrition")], "Y": [M("Employees")]},
      title="Left (Yes) vs stayed (No)",
      objects={"labels": [{"properties": {"show": {"expr": {"Literal": {"Value": "true"}}},
                                          "labelStyle": {"expr": {"Literal": {"Value": "'Percent of total'"}}}}}]})
p.add("clusteredColumnChart", 20, 474, 400, 232, {"Category": [C("AgeGroup")], "Y": [M("Attrition Rate %")]},
      title="Attrition rate by age group", objects=LABELS)
p.add("clusteredColumnChart", 888, 474, 372, 232, {"Category": [C("TenureBand")], "Y": [M("Attrition Rate %")]},
      title="Attrition rate by years at company", objects=LABELS)
pages.append(p)

# 2 recruitment and new joiners
p = frame("New joiners", "Recruitment view: new joiners and what they bring")
cards(p, [("New Joiners up to 1 Year", "New joiners (up to 1 year)"), ("New Joiner Share %", "Share of workforce"),
          ("New Joiner Attrition %", "New joiner attrition"),
          ("Avg Experience Before Joining", "Average years of experience before joining"),
          ("Avg Companies Worked Before", "Average companies worked at before")])
p.add("clusteredColumnChart", 20, 234, 620, 280, {"Category": [C("EducationField")], "Y": [M("Employees")]},
      title="Employees by education field", objects=LABELS)
p.add("clusteredColumnChart", 654, 234, 606, 280, {"Category": [C("EducationField")], "Y": [M("Attrition Rate %")]},
      title="Attrition rate by education field", objects=LABELS)
p.add("clusteredColumnChart", 20, 528, 620, 178, {"Category": [C("TenureBand")], "Y": [M("Employees")]},
      title="Employees by years at company (shows how many joined recently)", objects=LABELS)
p.text(654, 528, 606, 178, "This data set has no applicant, offer or time-to-hire fields, so recruitment is shown "
       "through new-joiner measures: how many, how many leave early, and how much experience they bring.",
       size=11, fcolor="#52606D")
pages.append(p)

# 3 satisfaction and performance
p = frame("Satisfaction and performance", "Satisfaction, performance and pay")
p.add("pivotTable", 20, 124, 620, 340, {"Rows": [C("JobRole")], "Columns": [C("JobSatisfactionLabel")],
                                         "Values": [M("Employees")]}, title="Employees by job role and job satisfaction")
p.add("clusteredBarChart", 654, 124, 606, 340, {"Category": [C("Department")], "Y": [M("Satisfaction Index")]},
      title="Satisfaction index by department", objects=LABELS)
p.add("clusteredColumnChart", 20, 478, 360, 228, {"Category": [C("WorkLifeBalanceLabel")], "Y": [M("Attrition Rate %")]},
      title="Attrition rate by work-life balance", objects=LABELS)
p.add("clusteredColumnChart", 394, 478, 360, 228, {"Category": [C("PerformanceRatingLabel")], "Y": [M("Attrition Rate %")]},
      title="Attrition rate by performance rating", objects=LABELS)
p.add("scatterChart", 768, 478, 492, 228, {"Category": [C("JobRole")], "X": [M("Avg Monthly Income")],
                                           "Y": [M("Attrition Rate %")]},
      title="Pay vs attrition by job role",
      objects={"categoryLabels": [{"properties": {"show": {"expr": {"Literal": {"Value": "true"}}}}}]})
pages.append(p)

# 4 drivers
p = frame("Drivers of attrition", "What is linked to people leaving")
p.add("clusteredColumnChart", 20, 124, 300, 280, {"Category": [C("OverTime")], "Y": [M("Attrition Rate %")]},
      title="Overtime", objects=LABELS)
p.add("clusteredColumnChart", 334, 124, 400, 280, {"Category": [C("BusinessTravel")], "Y": [M("Attrition Rate %")]},
      title="Business travel", objects=LABELS)
p.add("clusteredColumnChart", 748, 124, 512, 280, {"Category": [C("IncomeBand")], "Y": [M("Attrition Rate %")]},
      title="Monthly income band", objects=LABELS)
p.add("clusteredColumnChart", 20, 418, 400, 288, {"Category": [C("StockOptionLevel")], "Y": [M("Attrition Rate %")]},
      title="Stock option level", objects=LABELS)
p.add("clusteredColumnChart", 434, 418, 400, 288, {"Category": [C("YearsSinceLastPromotion")], "Y": [M("Attrition Rate %")]},
      title="Years since last promotion",
      objects={"labels": [{"properties": {"show": {"expr": {"Literal": {"Value": "true"}}}}}],
               "categoryAxis": [{"properties": {"axisType": {"expr": {"Literal": {"Value": "'Categorical'"}}}}}]})
p.add("clusteredColumnChart", 848, 418, 412, 288, {"Category": [C("MaritalStatus")], "Y": [M("Attrition Rate %")]},
      title="Marital status (descriptive only)", objects=LABELS)
pages.append(p)

# 5 predictive
p = frame("Attrition risk", "Predictive view: attrition-risk score (logistic regression, ROC AUC 0.83)")
cards(p, [("High Risk Employees", "High-risk employees"), ("High Risk Still Employed", "High-risk and still employed"),
          ("Expected Leavers", "Expected leavers (sum of risk)"), ("Avg Attrition Risk %", "Average attrition risk")])
p.add("clusteredColumnChart", 20, 234, 400, 220, {"Category": [C("RiskBand")], "Y": [M("Employees")]},
      title="Employees by risk band", objects=LABELS)
p.add("clusteredColumnChart", 434, 234, 400, 220, {"Category": [C("RiskBand")], "Y": [M("Attrition Rate %")]},
      title="Share who actually left, by risk band", objects=LABELS)
p.text(848, 234, 412, 220, "The score is made by scripts/prepare_hr.py. Each employee is scored by a model "
       "that did not see them (5-fold out-of-fold). Left rate: Low band about 6%, High band about 64%. "
       "Use it as a reason to talk with people, never as a decision on its own.", size=11, fcolor="#52606D")
p.add("tableEx", 20, 468, 1240, 238,
      {"Values": [C("EmployeeNumber"), C("JobRole"), C("Department"), C("OverTime"), C("YearsAtCompany"),
                  C("RiskBand"), C("AttritionRisk"), C("AttritionFlag")]},
      title="Employees, highest attrition risk first (AttritionFlag 1 = already left)",
      sort=(C("AttritionRisk"), "Descending"))
pages.append(p)

theme = {"name": "CodeAlphaHR",
         "dataColors": ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9", "#7A7A7A", "#F0E442"],
         "background": "#FFFFFF", "foreground": "#1F2933", "tableAccent": "#0072B2",
         "textClasses": {"title": {"fontFace": "Segoe UI Semibold", "fontSize": 12},
                         "callout": {"fontFace": "Segoe UI Semibold", "fontSize": 24},
                         "label": {"fontFace": "Segoe UI", "fontSize": 10}}}
write_report(report, pages)
apply_theme(report, "CodeAlphaHR", theme)
sb = {("HR", "AgeGroup"): "AgeGroupSort", ("HR", "TenureBand"): "TenureBandSort", ("HR", "IncomeBand"): "IncomeBandSort",
      ("HR", "RiskBand"): "RiskBandSort", ("HR", "JobSatisfactionLabel"): "JobSatisfaction",
      ("HR", "WorkLifeBalanceLabel"): "WorkLifeBalance", ("HR", "PerformanceRatingLabel"): "PerformanceRating",
      ("HR", "EducationLabel"): "Education"}
patch_tmdl(model, [(r"%$|pts$", "0.0%"), (r"Income", "#,0"), (r"Avg|Index|Rating|Experience|Tenure", "0.00"),
                   (r".*", "#,0")],
           hide_columns=("x",), sort_by=sb)
print("pages:", len(pages), "visuals:", sum(len(x.visuals) for x in pages))
