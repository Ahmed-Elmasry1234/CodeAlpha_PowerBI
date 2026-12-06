# Dashboard generator (PBIR)

These Python scripts wrote the pages and visuals of the three dashboards as **PBIR** text files (Power BI report format) next to a TMDL semantic model. The dashboards were then opened in Power BI Desktop, checked against `scripts/expected_values.py`, and saved as `.pbix`.

| File | Purpose |
|---|---|
| `pbir_lib.py` | Small helper library: pages, cards, slicers, charts, theme, and fixes to the TMDL model (formats, hidden columns, sort-by-column, map data categories) |
| `build_task1.py` | Financial Health: 5 pages, 47 visuals |
| `build_task2.py` | HR Analytics: 5 pages, 54 visuals |
| `build_task3.py` | Real Estate: 5 pages, 46 visuals |

## Use
Create the project once in Power BI Desktop (load the CSV files, add the measures from `dax/define_measures.dax`, save as **Power BI project** `.pbip`). Close Power BI, then run:

```
python tools/pbir/build_task3.py Task3_RealEstateMarketTrends/dashboard
```

Re-open the `.pbip`. The scripts can be run again at any time (they replace the report pages). Python 3 only, no extra packages.

**Note (Task 1):** the Forecast on page 5 was added by hand in Power BI (Analytics pane) after the pages were generated, and the legend on that chart was removed because Power BI does not forecast a chart with a legend. Running `build_task1.py` again rebuilds that chart without the forecast, so add it again (Analytics > Forecast, length 2, confidence 90 %).

## Why generated?
Placing 150 visuals by hand is slow and easy to get wrong; a script keeps layout, colours and fields consistent. Everything was still checked on screen in Power BI.
