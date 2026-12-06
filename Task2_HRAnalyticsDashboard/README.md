# Task 2 - Human Resources Analytics Dashboard

A Power BI dashboard on employee turnover, satisfaction, performance, pay, and new-joiner behaviour, with a machine-learning attrition-risk score for predictive analytics.

## Data
`data/ibm_raw.csv` is the public "IBM HR Analytics Employee Attrition" data set (1,470 employees, 35 columns; ODbL / DbCL licence; copy from IBM's `employee-attrition-aif360` GitHub repo, originally from Kaggle). **It is a fictional data set made by IBM data scientists**, so it shows method, not a real company.

`scripts/prepare_hr.py` makes `data/employees.csv`:
- drops 3 columns with a single value (EmployeeCount, Over18, StandardHours)
- adds readable labels for the 1-to-4 survey codes, plus AgeGroup, TenureBand, IncomeBand and sort keys
- adds `AttritionFlag` (1 = left) and the predictive columns `AttritionRisk` and `RiskBand`

### Attrition-risk score
Logistic regression on all remaining columns (except the outcome and the employee id), scored with **5-fold out-of-fold predictions**, so nobody is scored by a model that saw them. ROC AUC = **0.831**. Left rate by band: Low 5.9 % (979 employees), Medium 20.2 % (307), High 63.6 % (184). See `data/model_report.json`.

## What is in the folder
- `data/` raw data, cleaned `employees.csv`, `model_report.json`
- `scripts/prepare_hr.py`, `scripts/expected_values.py`
- `dax/measures.dax` all measures
- `BUILD_GUIDE.md` step-by-step build of 5 pages
- `dashboard/` the finished `.pbix` dashboard and the same dashboard as a Power BI project (`.pbip`)

## Notes and limits
- No applicant, offer or time-to-hire fields exist in this data, so "recruitment metrics" are new-joiner measures (share, attrition, prior experience, education mix).
- The data is a single snapshot, not a time series; turnover trends are shown by tenure, age and role, not by month.
- Gender and marital status are kept for fairness checks. Do not use them to judge employees. The risk score is a conversation starter, not a decision tool.
