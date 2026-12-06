"""Clean the SEC 10-K extract for Power BI.

Input : data/sec_10k_extract.csv   (US$ millions, from SEC XBRL "companyfacts")
Output: data/financials_clean.csv  (adds TotalLiabilities where missing, FreeCashFlow, flags)
        data/company_profile.csv   (small dimension table)
"""
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"

df = pd.read_csv(DATA / "sec_10k_extract.csv")
assert len(df) == 32 and df.groupby("Company").size().eq(8).all()

# Nike and Target do not tag total liabilities: derive it from the balance-sheet identity.
df["TotalLiabilitiesDerived"] = df["TotalLiabilities"].isna().astype(int)
df["TotalLiabilities"] = df["TotalLiabilities"].fillna(df["TotalAssets"] - df["Equity"])

# Costco and Hershey: net income is after non-controlling interest / equity income,
# so PretaxIncome - IncomeTax does not equal NetIncome. Keep both as reported.
df["CapexOutflow"] = df["Capex"]                      # reported as a positive payment
df["FreeCashFlow"] = df["OperatingCashFlow"] - df["Capex"]
df["GrossProfit"] = df["Revenue"] - df["CostOfRevenue"]

# a balance-sheet check that must hold for every row (rounding tolerance 2)
chk = (df["TotalAssets"] - df["TotalLiabilities"] - df["Equity"]).abs()
assert chk.max() <= 2, chk.max()

df["PeriodEnd"] = pd.to_datetime(df["PeriodEnd"]).dt.strftime("%Y-%m-%d")
df.to_csv(DATA / "financials_clean.csv", index=False)

profile = pd.DataFrame({
    "Company": ["Nike", "Costco", "Target", "Hershey"],
    "Sector": ["Apparel and footwear", "Warehouse retail", "General retail", "Food and confectionery"],
    "FiscalYearEnds": ["May", "late Aug / early Sep", "late Jan / early Feb", "December"],
    "SECCIK": ["0000320187", "0000909832", "0000027419", "0000047111"],
    "FiscalYearNote": ["FY = year the fiscal year ends", "FY = year the fiscal year ends",
                       "FY = calendar year in which the fiscal year starts (FY2025 ends Jan 2026)",
                       "FY = calendar year"],
})
profile.to_csv(DATA / "company_profile.csv", index=False)
print(df.shape, "derived liabilities rows:", int(df["TotalLiabilitiesDerived"].sum()))
print(df.groupby("Company")[["Revenue", "NetIncome", "FreeCashFlow"]].sum())
