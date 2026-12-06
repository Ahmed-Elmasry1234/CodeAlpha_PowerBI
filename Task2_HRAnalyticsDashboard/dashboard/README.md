# Dashboard files

| File | What it is |
|---|---|
| `HR_Analytics.pbix` | Finished dashboard (5 pages, 54 visuals). Open it in Power BI Desktop (Windows). The data is already loaded inside the file, so every page works without a refresh. |
| `HR_Analytics.pbip`, `HR_Analytics.Report/`, `HR_Analytics.SemanticModel/` | The same dashboard as a Power BI **project** (text files: model in TMDL, report in PBIR). Good for Git and for reading the DAX and visual settings. |

## Refreshing the data on another computer
The queries point to the CSV files with a full Windows path (`C:\Users\Ahmed elmasry\Downloads\CodeAlpha_PowerBI\...`). If you clone this repo somewhere else, open **Transform data > Data source settings > Change source** and point each CSV to this repo's `data/` folder, then **Refresh**. Without a refresh the dashboard still opens and shows the saved data.

## Checking
Compare the cards with `python ../scripts/expected_values.py` (for example: 1,470 employees, 237 leavers (16.12 %)).
