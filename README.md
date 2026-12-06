# CodeAlpha PowerBI

Power BI tasks for the CodeAlpha internship (Tasks 1, 2 and 3 of the Power BI sheet). Each task has real data, a data-preparation script, DAX measures, a step-by-step build guide and a checking script.

| Task | Topic | Data |
|---|---|---|
| [Task1_FinancialHealthDashboard](Task1_FinancialHealthDashboard) | Income statements, balance sheets, cash flows, profitability, forecast and budget | SEC 10-K filings (Nike, Costco, Target, Hershey, FY2018-2025) |
| [Task2_HRAnalyticsDashboard](Task2_HRAnalyticsDashboard) | Turnover, satisfaction, performance, new joiners, attrition-risk prediction | IBM HR Analytics data set (fictional, public) |
| [Task3_RealEstateMarketTrends](Task3_RealEstateMarketTrends) | Prices, rental yields, supply and demand, economic indicators, map | Zillow Research and FRED, 30 US metros, 2019-2025 |

## How to use
1. Install Power BI Desktop (Windows).
2. Open the finished dashboard: `TaskX_.../dashboard/*.pbix` (data is saved inside, no refresh needed). To refresh from the CSV files, change the data-source path (see each `dashboard/README.md`).
3. Compare the cards with `python scripts/expected_values.py` in each task folder.
4. To build it yourself, follow `BUILD_GUIDE.md` in the task folder.
5. Re-create the cleaned data any time: `pip install -r requirements.txt`, then run each `scripts/prepare_*.py`.

## Folders
- `Task1_...`, `Task2_...`, `Task3_...`: data, scripts, DAX, build guide and the finished dashboard
- `tools/pbir/`: Python scripts that generated the report pages (see its README)

## Honest notes
- The dashboards were generated from files (PBIR) and then opened, checked and saved in Power BI Desktop.
- Task 2 uses IBM's fictional HR data set (public, ODbL): it shows method, not a real company. It has no applicant or time-to-hire fields, so recruitment is shown through new-joiner measures.
- Task 1 covers four large listed companies; the budget page is a what-if tool because public filings have no budgets.
- Task 3 is at metro level; gross rental yield ignores costs. Map visuals were disabled in the account used, so a longitude / latitude scatter is used.
- The sheet asks for 2 to 3 of 4 tasks; Task 4 (Educational Performance) was not chosen.
- Screenshots are not included; open the `.pbix` files to see every page.

Author: Ahmed Mohamed Abdelazeem.
