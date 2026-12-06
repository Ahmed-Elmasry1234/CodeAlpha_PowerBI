# Build guide: HR Analytics Dashboard (Power BI Desktop)

Time needed: about 60 to 90 minutes. Save the file as `dashboard/HR_Analytics.pbix`.

> **Ready-made option.** The finished dashboard is already in `dashboard/` (`.pbix` and `.pbip` project). It was generated from files by `tools/pbir/` and then opened, checked and saved in Power BI Desktop. This guide shows how to build the same thing by hand.

> **Where the measures live.** In the finished file all measures sit in one table called **KPIs** (made with `KPIs = ROW ( "x", 1 )`, column `x` hidden), not in the data table. You can do the same, or put them in the data table as written below.

> **Fast way to add measures.** Open **DAX query view** (left bar), paste `dax/define_measures.dax`, press **Run**, click one *Update model: Add new measure* link, then **Update model with changes** and confirm. All measures are created at once. Avoid `<=` in a measure name (the parser breaks).


## 1. Load the data
1. Home > Get data > Text/CSV > `data/employees.csv` > **Transform Data**.
2. Check types: all `*Sort`, `Age`, `JobLevel`, satisfaction codes, `MonthlyIncome`, `YearsAtCompany`, `AttritionFlag` = Whole number; `AttritionRisk` = Decimal number; the rest = Text. Name the table **HR**. Close and Apply.
3. Sort-by-column (Data view > select column > Column tools > Sort by column):
   - `AgeGroup` by `AgeGroupSort`, `TenureBand` by `TenureBandSort`, `IncomeBand` by `IncomeBandSort`, `RiskBand` by `RiskBandSort`
   - `JobSatisfactionLabel` by `JobSatisfaction`, `EnvironmentSatisfactionLabel` by `EnvironmentSatisfaction`, `EducationLabel` by `Education`
4. Set `AttritionFlag`, `AttritionRisk`, and every code column to **Don't summarize**.

## 2. Add the measures
Select table **HR** and paste each measure from `dax/measures.dax`. Format: rates = Percentage (1 decimal), averages = Decimal (2 places), counts = Whole number.

## 3. Pages and visuals
Add slicers on every page (sync them): Department and JobRole. Gender and Marital Status stay in the data for fairness checks only; do not use them to judge employees.

**Page 1 - Overview (turnover)**
- Cards: Employees, Leavers, Attrition Rate %, Avg Tenure Years, Avg Monthly Income.
- Bar: Attrition Rate % by Department; bar: by JobRole (sorted high to low).
- Column: Attrition Rate % by AgeGroup, by TenureBand.
- Donut: Leavers vs Stayers.

**Page 2 - Recruitment and new joiners**
- Cards: New Joiners up to 1 Year, New Joiner Share %, New Joiner Attrition %, Avg Experience Before Joining.
- Column: Employees by EducationField; column: Attrition Rate % by EducationField.
- Column: Employees by TenureBand (shows how many joined recently).
- Text box: "This data has no applicant or time-to-hire fields, so recruitment is shown through new-joiner measures."

**Page 3 - Satisfaction and performance**
- Matrix (heat map): Rows = JobRole, Columns = JobSatisfactionLabel, Values = Employees, with background colour scale.
- Clustered bar: Satisfaction Index by Department; Attrition Rate % by WorkLifeBalance label.
- Column: Attrition Rate % by PerformanceRatingLabel; card: High Performer Attrition %.
- Scatter: X = Avg Monthly Income, Y = Attrition Rate %, Details = JobRole.

**Page 4 - Drivers (what pushes people out)**
- Clustered column: Overtime Attrition % vs No Overtime Attrition %.
- Column: Attrition Rate % by BusinessTravel, MaritalStatus (descriptive only), StockOptionLevel, IncomeBand.
- Line/column: Attrition Rate % by Avg Years Since Promotion bands (use YearsSinceLastPromotion on X).
- Key influencers visual: Analyze = AttritionFlag (field set to *Categorical*, outcome 1), Explain by = OverTime, JobRole, MonthlyIncome, YearsAtCompany, BusinessTravel, WorkLifeBalance.

**Page 5 - Predictive: attrition risk**
- Cards: High Risk Employees, High Risk Still Employed, Expected Leavers, Avg Attrition Risk %.
- Column: Employees by RiskBand; column: Left Rate in each band (Attrition Rate % by RiskBand) - this proves the score works.
- Table (filter RiskBand = High and AttritionFlag = 0): EmployeeNumber, JobRole, Department, MonthlyIncome, YearsAtCompany, OverTime, AttritionRisk. This is the "who to talk to" list.
- Text box: "Scores come from a logistic regression (5-fold out-of-fold). ROC AUC 0.83. Use as a conversation starter, never as a decision on its own."

## 4. Check your numbers
Run `python scripts/expected_values.py`. All employees: 1,470 employees, 237 leavers, Attrition 16.12 %, Avg Job Satisfaction 2.73, Overtime attrition 30.53 % vs 10.44 %, High-risk employees 184 (67 still employed).

## 5. Finish
Export a PDF, save one screenshot per page in `dashboard/screenshots/`, save the .pbix.
