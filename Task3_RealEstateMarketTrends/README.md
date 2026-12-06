# Task 3 - Real Estate Market Trends Dashboard

A Power BI dashboard on US home prices, rents, rental yields, demand and supply for the 30 largest metro areas, 2019 to 2025, with economic indicators and a map.

## Data (real)
| File | Source | Content |
|---|---|---|
| `metro_housing_2019_2025.csv` | Zillow Research | 30 metros x 7 years: ZHVI (home value, December), ZORI (rent, December), active listings (yearly average), sales count (yearly sum) |
| `us_economic_indicators_2019_2025.csv` | FRED (St. Louis Fed) | Yearly averages: 30-year mortgage rate, unemployment, CPI, fed funds rate, housing starts, median sales price |
| `metro_locations.csv` | Typed by hand | Approximate city-centre latitude and longitude, and region, for the map |
| `metro_housing_clean.csv` | `scripts/prepare_realestate.py` | Adds gross rental yield (12 x rent / value), price and rent growth, price-to-rent, months of supply |

Zillow series used: ZHVI mid-tier, smoothed, seasonally adjusted, all homes; ZORI smoothed, all homes plus multifamily; for-sale inventory smoothed (single family and condo); sales count (Zillow "sales count nowcast").

## What is in the folder
`data/`, `scripts/` (prepare and expected values), `dax/measures.dax`, `BUILD_GUIDE.md` (5 pages), `dashboard/` (finished `.pbix` and the `.pbip` project).

## Notes and limits
- Metro-level, not city or neighbourhood level. Averages across metros are simple averages (not weighted by size).
- "Gross" rental yield ignores tax, costs and vacancy. It is a screening number, not an investment return.
- Three metro-years have no sales count in the source (Houston 2023, Detroit 2020, Cincinnati 2022): they are left blank and excluded from Months of Supply.
- 2025 CPI and unemployment annual averages are blank in the source extract.
- Data for 2026 exists in the sources but is incomplete, so 2019 to 2025 is used.
