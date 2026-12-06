"""Numbers to compare with the Power BI cards (same maths as the DAX measures)."""
from pathlib import Path
import pandas as pd
d = pd.read_csv(Path(__file__).resolve().parent.parent / "data" / "metro_housing_clean.csv")
for yr in (2019, 2025):
    y = d[d.Year == yr]
    print(yr, "avg home value", round(y.ZHVI_Dec.mean()), "| avg rent", round(y.ZORI_Dec.mean()),
          "| gross yield %", round(12 * y.ZORI_Dec.mean() / y.ZHVI_Dec.mean() * 100, 2))
y = d[(d.Year == 2025) & d.Sales_Total.notna()]
print("2025 sales", int(d[d.Year == 2025].Sales_Total.sum()), "| months of supply", round(y.ActiveListings_Avg.sum() / (y.Sales_Total.sum() / 12), 2))
a = d[d.Year == 2019].set_index("Metro").ZHVI_Dec; b = d[d.Year == 2025].set_index("Metro").ZHVI_Dec
print("Top 3 appreciation 2019-2025 %:", ((b / a - 1) * 100).round(1).sort_values(ascending=False).head(3).to_dict())
print("Top 3 yield 2025 %:", d[d.Year == 2025].set_index("Metro").GrossRentalYieldPct.sort_values(ascending=False).head(3).to_dict())
