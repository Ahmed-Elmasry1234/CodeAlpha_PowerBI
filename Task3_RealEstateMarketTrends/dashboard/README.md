# Dashboard files

| File | What it is |
|---|---|
| `Real_Estate_Trends.pbix` | Finished dashboard (5 pages, 46 visuals). Open it in Power BI Desktop (Windows). The data is already loaded inside the file, so every page works without a refresh. |
| `Real_Estate_Trends.pbip`, `Real_Estate_Trends.Report/`, `Real_Estate_Trends.SemanticModel/` | The same dashboard as a Power BI **project** (text files: model in TMDL, report in PBIR). Good for Git and for reading the DAX and visual settings. |

## Refreshing the data on another computer
The queries point to the CSV files with a full Windows path (`C:\Users\Ahmed elmasry\Downloads\CodeAlpha_PowerBI\...`). If you clone this repo somewhere else, open **Transform data > Data source settings > Change source** and point each CSV to this repo's `data/` folder, then **Refresh**. Without a refresh the dashboard still opens and shows the saved data.

## Checking
Compare the cards with `python ../scripts/expected_values.py` (for example: 2025 average home value 490,111).

Map visuals are switched off in the tenant used for the build, so page 5 draws the metros as a longitude / latitude scatter (bubble = average home value). With maps enabled you can swap it for a Map visual.
