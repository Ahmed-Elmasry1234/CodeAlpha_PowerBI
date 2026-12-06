"""Numbers to compare with the Power BI cards (same maths as the DAX measures)."""
from pathlib import Path
import pandas as pd
d = pd.read_csv(Path(__file__).resolve().parent.parent / "data" / "financials_clean.csv")
a = d[d.Company.isin(["Nike", "Costco", "Target", "Hershey"])]
print("ALL companies, ALL years")
print("  Revenue          ", a.Revenue.sum())
print("  Net income       ", a.NetIncome.sum())
print("  Net margin %     ", round(a.NetIncome.sum() / a.Revenue.sum() * 100, 2))
print("  Free cash flow   ", (a.OperatingCashFlow - a.Capex).sum())
print("Per company, FY2025")
y = d[d.FiscalYear == 2025].set_index("Company")
out = pd.DataFrame({
    "Revenue": y.Revenue,
    "GrossMarginPct": ((y.Revenue - y.CostOfRevenue) / y.Revenue * 100).round(2),
    "NetMarginPct": (y.NetIncome / y.Revenue * 100).round(2),
    "ROEPct": (y.NetIncome / y.Equity * 100).round(2),
    "CurrentRatio": (y.CurrentAssets / y.CurrentLiabilities).round(2),
    "LiabToEquity": (y.TotalLiabilities / y.Equity).round(2),
    "FCF": y.OperatingCashFlow - y.Capex,
})
print(out.to_string())
f = d[d.FiscalYear.isin([2018, 2025])].pivot(index="Company", columns="FiscalYear", values="Revenue")
print("Revenue CAGR 2018-2025 %:", ((f[2025] / f[2018]) ** (1 / 7) - 1).mul(100).round(2).to_dict())
