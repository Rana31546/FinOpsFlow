import duckdb
from pathlib import Path

base_dir = Path(__file__).resolve().parent.parent

data_dir = base_dir / "data"
db_dir = base_dir / "database"

db_dir.mkdir(exist_ok=True)

con = duckdb.connect(str(db_dir / "finopsflow.duckdb"))

for name in ["aws_billing", "azure_billing"]:
    file = data_dir / f"{name}.parquet"

    con.execute(
        f"CREATE OR REPLACE TABLE {name} AS SELECT * FROM read_parquet(?)",
        [str(file)]
    )

    count = con.execute(
        f"SELECT COUNT(*) FROM {name}"
    ).fetchone()[0]

    print(f"{name}: {count} records loaded")

con.close()

print("DuckDB setup successful!")