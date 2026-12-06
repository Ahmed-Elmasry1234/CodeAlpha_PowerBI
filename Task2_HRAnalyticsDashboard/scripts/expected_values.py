"""Numbers to compare with the Power BI cards (same maths as the DAX measures)."""
from pathlib import Path
import pandas as pd
d = pd.read_csv(Path(__file__).resolve().parent.parent / "data" / "employees.csv")
print("Employees", len(d), "| Leavers", d.AttritionFlag.sum(), "| Attrition %", round(d.AttritionFlag.mean() * 100, 2))
print("Avg job satisfaction", round(d.JobSatisfaction.mean(), 3), "| Avg monthly income", round(d.MonthlyIncome.mean(), 1))
print("Median monthly income", d.MonthlyIncome.median(), "| Avg tenure", round(d.YearsAtCompany.mean(), 2))
print("Overtime attrition %", round(d[d.OverTime == "Yes"].AttritionFlag.mean() * 100, 2),
      "| No overtime %", round(d[d.OverTime == "No"].AttritionFlag.mean() * 100, 2))
print("New joiner (<=1y) share %", round((d.YearsAtCompany <= 1).mean() * 100, 2),
      "| their attrition %", round(d[d.YearsAtCompany <= 1].AttritionFlag.mean() * 100, 2))
print("Avg experience before joining", round((d.TotalWorkingYears - d.YearsAtCompany).mean(), 2))
print("Expected leavers (sum of risk)", round(d.AttritionRisk.sum(), 1))
print("High-risk employees", (d.RiskBand == "High").sum(), "| still employed", ((d.RiskBand == "High") & (d.AttritionFlag == 0)).sum())
print("Attrition % by department:\n", (d.groupby("Department").AttritionFlag.mean() * 100).round(2).to_string())
print("Attrition % by job role:\n", (d.groupby("JobRole").AttritionFlag.mean() * 100).round(1).sort_values(ascending=False).to_string())
