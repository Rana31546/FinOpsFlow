import pandas as pd
from pathlib import Path

data_dir = Path(__file__).resolve().parent.parent / "data"

for file in data_dir.glob("*.csv"):
    df = pd.read_csv(file)
    df.to_parquet(file.with_suffix(".parquet"), index=False)
    print(f"{file.stem}: {len(df)} records converted")

print("Parquet conversion successful!")
