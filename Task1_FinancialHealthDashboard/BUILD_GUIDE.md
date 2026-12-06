# Build guide: Financial Health Dashboard (Power BI Desktop)

Time needed: about 60 to 90 minutes. Save the file as `dashboard/Financial_Health.pbix`.

> **Ready-made option.** The finished dashboard is already in `dashboard/` (`.pbix` and `.pbip` project). It was generated from files by `tools/pbir/` and then opened, checked and saved in Power BI Desktop. This guide shows how to build the same thing by hand.

> **Where the measures live.** In the finished file all measures sit in one table called **KPIs** (made with `KPIs = ROW ( "x", 1 )`, column `x` hidden), not in the data table. You can do the same, or put them in the data table as written below.

> **Fast way to add measures.** Open **DAX query view** (left bar), paste `dax/define_measures.dax`, press **Run**, click one *Update model: Add new measure* link, then **Update model with changes** and confirm. All measures are created at once. Avoid `<=` in a measure name (the parser breaks).


## 1. Load the data
1. Home > Get data > Text/CSV > `data/financials_clean.csv` > **Transform Data**.
2. In Power Query set types: `Company`, `PeriodEnd` (Date) ... text/date; `FiscalYear` = **Whole number**; every money column = **Decimal number**. Do not format `FiscalYear` as a date.
3. Repeat for `data/company_profile.csv`. Name the tables **Fin** and **Company**. Close and Apply.
4. Model view: relationship **Fin[Company] -> Company[Company]** (many to one, single direction).
5. Fin[FiscalYear]: Column tools > Summarization = **Don't summarize**.

## 2. Add the measures
1. Create the two what-if tables first: Modeling > New table, paste:
   - `Growth Assumption = GENERATESERIES ( -0.10, 0.20, 0.01 )` (its column is named **Value**; the measures read `[Value]`)
   - `Margin Assumption = GENERATESERIES ( -0.03, 0.03, 0.005 )`
2. Select table **Fin**, then paste every measure from `dax/measures.dax` (one New measure each).
3. Format: all `%` measures = Percentage, 1 decimal; ratios = Decimal, 2 places; money = Whole number with thousands separator.

## 3. Pages and visuals
Use a light background, one accent colour per company (Nike, Costco, Target, Hershey) and keep the same colour for the same company on every page. Add a **Company** slicer (tile style) and a **FiscalYear** slicer (between) to every page: View > Sync slicers.

**Page 1 - Overview**
- Cards: Revenue, Net Income, Net Profit Margin %, Free Cash Flow, Current Ratio.
- Line chart: X = FiscalYear, Y = Revenue, Legend = Company.
- Clustered column: X = Company, Y = Net Profit Margin %.
- Table: Company, Revenue CAGR %, ROE %, Liabilities to Equity, Margin Status, Liquidity Status.

**Page 2 - Income statement and profitability**
- Matrix: Rows = Company then FiscalYear, Values = Revenue, Cost of Revenue, Gross Profit, Pretax Income, Income Tax, Net Income.
- Line chart: FiscalYear, Y = Gross Margin %, Pretax Margin %, Net Profit Margin % (one company at a time via slicer).
- Column chart: Revenue YoY %, X = FiscalYear.

**Page 3 - Balance sheet and liquidity**
- Clustered column: X = FiscalYear, Y = Total Assets, Total Liabilities, Equity.
- Line chart: Current Ratio and Cash Ratio by FiscalYear.
- Line chart: Liabilities to Equity by FiscalYear, Legend = Company.
- Table: ROE %, ROA %, Asset Turnover.
- Add a small text box: "Nike and Target liabilities = total assets minus equity (not tagged in filings)."

**Page 4 - Cash flow**
- Clustered column: Operating, Investing, Financing Cash Flow by FiscalYear.
- Line: Free Cash Flow and FCF Margin %.
- Card: Cash Conversion. Table by company: Capex, Free Cash Flow, Cash Conversion.

**Page 5 - Forecast and budget**
- Line chart: X = FiscalYear (set X axis type to **Continuous**), Y = Revenue. Analytics pane > **Forecast** > Forecast length 2 points, Confidence interval 90%, Seasonality left on Auto. Remove the Legend field first (Power BI cannot forecast a chart that has a legend) and pick a company in the slicer to see one company; with no company picked the line is the total of all four.
- Two slicers made from the what-if tables (Growth Assumption, Margin Assumption).
- Cards: Revenue Latest, Budget Revenue Next Year, Budget vs Latest Revenue, Budget Net Income Next Year.
- Text box that says the forecast is a simple statistical trend, not advice.

## 4. Check your numbers
Run `python scripts/expected_values.py` and compare. With all companies and all years selected you must see Revenue 2,867,243, Net Income 121,590, Net Profit Margin 4.24 %, Free Cash Flow 119,346. FY2025 Nike: Net margin 6.95 %, ROE 24.36 %, Current Ratio 2.21.

## 5. Finish
File > Export > PDF for a copy, take one screenshot per page into `dashboard/screenshots/`, and save the .pbix.
