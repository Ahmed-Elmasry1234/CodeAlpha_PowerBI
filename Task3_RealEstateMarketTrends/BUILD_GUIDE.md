# Build guide: Real Estate Market Trends (Power BI Desktop)

Time needed: about 60 to 90 minutes. Save the file as `dashboard/Real_Estate_Trends.pbix`.

> **Ready-made option.** The finished dashboard is already in `dashboard/` (`.pbix` and `.pbip` project). It was generated from files by `tools/pbir/` and then opened, checked and saved in Power BI Desktop. This guide shows how to build the same thing by hand.

> **Where the measures live.** In the finished file all measures sit in one table called **KPIs** (made with `KPIs = ROW ( "x", 1 )`, column `x` hidden), not in the data table. You can do the same, or put them in the data table as written below.

> **Fast way to add measures.** Open **DAX query view** (left bar), paste `dax/define_measures.dax`, press **Run**, click one *Update model: Add new measure* link, then **Update model with changes** and confirm. All measures are created at once. Avoid `<=` in a measure name (the parser breaks).


## 1. Load the data
1. Get data > Text/CSV for each file, then **Transform Data**:
   - `data/metro_housing_clean.csv` -> table **Housing**
   - `data/metro_locations.csv` -> table **Metro** (set Latitude and Longitude to Decimal number; Column tools > Data category: Latitude / Longitude)
   - `data/us_economic_indicators_2019_2025.csv` -> table **Econ**
2. Types: `Year` = Whole number in Housing and Econ; all other numbers = Decimal number. Blank cells stay blank (do not replace with 0).
3. Model view: **Housing[Metro] -> Metro[Metro]** and **Housing[Year] -> Econ[Year]** (both many to one, single direction).
4. Set `Year`, `RegionID`, `SizeRank` to **Don't summarize**.

## 2. Add the measures
Select table **Housing** and paste every measure from `dax/measures.dax`. Format: yields and changes = Percentage (1 to 2 decimals), money = Whole number with `$`, Months of Supply = Decimal 1 place.

## 3. Pages and visuals
Slicers on every page: Year (single select, default 2025), Metro[Region], Housing[Metro].

**Page 1 - Market overview**
- Cards: Avg Home Value, Avg Monthly Rent, Gross Rental Yield %, Home Value YoY %, Months of Supply.
- Line chart: X = Year, Y = Avg Home Value; second line chart: Avg Monthly Rent.
- Bar: Home Value Change since 2019 % by Metro (top 10).

**Page 2 - Prices and rental yields**
- Matrix heat map: Rows = Metro, Columns = Year, Values = Gross Rental Yield %, background colour scale (low red, high green).
- Scatter: X = Avg Home Value, Y = Gross Rental Yield %, Details = Metro, Size = Home Sales.
- Table: Metro, Yield Rank, Appreciation Rank, Price to Annual Rent.

**Page 3 - Demand and supply**
- Column: Home Sales by Year; line: Months of Supply by Year.
- Bar: Months of Supply by Metro with Market Type as tooltip.
- Clustered column: Avg Active Listings vs Home Sales by Year (use two charts if the scales differ).
- Note: Houston 2023, Detroit 2020 and Cincinnati 2022 have no sales figure in the source and are left out of Months of Supply.

**Page 4 - Economic indicators**
- Line chart: Year vs Mortgage Rate % and Fed Funds Rate %.
- Combo (line and column): columns = Avg Home Value, line = Mortgage Rate %.
- Cards: Monthly Payment (20% down), Payment to Rent Ratio; line chart of both by Year.
- Table: Year, CPI Index, Unemployment Rate %, Housing Starts (thousands), US Median Sales Price. (2025 CPI and unemployment are blank in the source.)

**Page 5 - Geographic map (heat map)**
- **Map** visual (needs internet and the Map visuals option enabled in File > Options > Security): Latitude = Metro[Latitude], Longitude = Metro[Longitude], Location = Housing[Metro], Bubble size = Avg Home Value, Legend or colour saturation = Gross Rental Yield %.
- If maps are blocked on your account (as in the account used for the finished file), use a **Scatter** chart: Category = Metro[Metro], X = Average of Metro[Longitude], Y = Average of Metro[Latitude], Size = Avg Home Value Latest. Use `Metro[Metro]` (the table that holds the coordinates), not `Housing[Metro]`, otherwise every point lands in the same place. Add a bar chart by Region next to it.
- Table next to the map: Metro, Avg Home Value, Gross Rental Yield %, Home Value YoY %.

## 4. Check your numbers
Run `python scripts/expected_values.py`. Year 2025 all metros: Avg Home Value 490,111, Avg Monthly Rent 2,006, Gross Yield 4.91 %, Months of Supply 3.97. Year 2019: Avg Home Value 347,908, Yield 5.28 %. Best yield 2025: Pittsburgh 7.62 %.

## 5. Finish
Export PDF, one screenshot per page in `dashboard/screenshots/`, save the .pbix.
