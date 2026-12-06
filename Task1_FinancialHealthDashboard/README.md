# Task 1 - Financial Health Dashboard

A Power BI dashboard on the financial health of four US public companies (Nike, Costco, Target, Hershey), fiscal years 2018 to 2025. It covers income statements, balance sheets, cash flows, profitability trends, and a simple forecast and budget tool.

## Data (real)
Source: SEC EDGAR XBRL "companyfacts" API (Form 10-K, full-year values), US$ millions. `data/sec_10k_extract.csv` is the raw extract (32 rows = 4 companies x 8 years). `scripts/prepare_financials.py` makes `data/financials_clean.csv`.

| Column | Meaning |
|---|---|
| Company, FiscalYear, PeriodEnd | Company, fiscal year, balance-sheet date |
| Revenue, CostOfRevenue, PretaxIncome, IncomeTax, NetIncome | Income statement |
| CurrentAssets, TotalAssets, CurrentLiabilities, TotalLiabilities, Equity, Cash | Balance sheet (year end) |
| OperatingCashFlow, InvestingCashFlow, FinancingCashFlow, Capex | Cash-flow statement |
| TotalLiabilitiesDerived | 1 where liabilities = total assets - equity (Nike, Target) |
| GrossProfit, FreeCashFlow | Added: revenue - cost, operating cash flow - capex |

## What is in the folder
- `data/` raw and cleaned CSV files
- `scripts/prepare_financials.py` cleaning and checks (balance sheet must balance within 2)
- `scripts/expected_values.py` numbers to compare with the dashboard
- `dax/measures.dax` all measures (margins, ROE, ROA, liquidity, leverage, cash flow, growth, budget)
- `BUILD_GUIDE.md` step-by-step build of 5 pages
- `dashboard/` the finished `.pbix` dashboard and the same dashboard as a Power BI project (`.pbip`)

## Notes and limits
- Target's fiscal year is named by the calendar year it starts (FY2025 ends 31 Jan 2026).
- Costco and Hershey net income is after non-controlling interest / equity income, so pretax income minus tax does not equal net income exactly.
- Four large companies, not small businesses. No budget file exists in public filings, so the budget page is a what-if tool (growth and margin sliders).
- The forecast is a simple statistical trend on 8 points; it is a demonstration, not advice.
