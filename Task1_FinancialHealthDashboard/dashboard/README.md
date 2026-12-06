# Dashboard files

| File | What it is |
|---|---|
| `Financial_Health.pbix` | Finished dashboard (5 pages, 47 visuals). Open it in Power BI Desktop (Windows). The data is already loaded inside the file, so every page works without a refresh. |
| `Financial_Health.pbip`, `Financial_Health.Report/`, `Financial_Health.SemanticModel/` | The same dashboard as a Power BI **project** (text files: model in TMDL, report in PBIR). Good for Git and for reading the DAX and visual settings. |

## Refreshing the data on another computer
The queries point to the CSV files with a full Windows path (`C:\Users\Ahmed elmasry\Downloads\CodeAlpha_PowerBI\...`). If you clone this repo somewhere else, open **Transform data > Data source settings > Change source** and point each CSV to this repo's `data/` folder, then **Refresh**. Without a refresh the dashboard still opens and shows the saved data.

## Checking
Compare the cards with `python ../scripts/expected_values.py` (for example: Revenue 2,867,243, Net Income 121,590).

Page 5 has the budget what-if tool (growth and margin sliders) and a revenue line chart with the Power BI **Forecast** (2 years ahead, 90 % confidence). The forecast is a simple statistical trend on eight yearly points, not advice. It uses all companies together unless you pick a company in the slicer.
