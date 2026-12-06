"""Add rate and growth columns for Power BI and attach metro coordinates.

Input : data/metro_housing_2019_2025.csv, data/us_economic_indicators_2019_2025.csv
Output: data/metro_housing_clean.csv, data/metro_locations.csv
Coordinates are the approximate city-centre latitude/longitude of the principal city
(typed in by hand; used only to place map bubbles).
"""
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"
df = pd.read_csv(DATA / "metro_housing_2019_2025.csv")
assert df.shape == (210, 9) and df.groupby("Metro").size().eq(7).all()
df = df.sort_values(["Metro", "Year"]).reset_index(drop=True)
df["GrossRentalYieldPct"] = (12 * df["ZORI_Dec"] / df["ZHVI_Dec"] * 100).round(3)
df["PriceYoYPct"] = (df.groupby("Metro")["ZHVI_Dec"].pct_change() * 100).round(2)
df["RentYoYPct"] = (df.groupby("Metro")["ZORI_Dec"].pct_change() * 100).round(2)
df["PriceToAnnualRent"] = (df["ZHVI_Dec"] / (12 * df["ZORI_Dec"])).round(2)
df["MonthsOfSupply"] = (df["ActiveListings_Avg"] / (df["Sales_Total"] / 12)).round(2)
df.to_csv(DATA / "metro_housing_clean.csv", index=False)
print(df[df.Year == 2025][["Metro", "ZHVI_Dec", "GrossRentalYieldPct", "PriceYoYPct"]].head(8))
print(sorted(df.Metro.unique()))
