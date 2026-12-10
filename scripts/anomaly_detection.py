import duckdb
from pathlib import Path

base_dir = Path(__file__).resolve().parent.parent

con = duckdb.connect(
    str(base_dir / "database" / "finopsflow.duckdb")
)

query = """
WITH daily_cost AS (
    SELECT
        CAST("lineItem/UsageStartDate" AS DATE) AS date,
        SUM("lineItem/UnblendedCost") AS cost
    FROM aws_billing
    GROUP BY 1
),
stats AS (
    SELECT
        AVG(cost) AS avg_cost,
        STDDEV(cost) AS std_cost
    FROM daily_cost
)
SELECT
    date,
    ROUND(cost, 2) AS daily_cost,
    ROUND(avg_cost, 2) AS average_cost,
    CASE
        WHEN cost > avg_cost + 2 * std_cost
        THEN 'Anomaly'
        ELSE 'Normal'
    END AS status
FROM daily_cost
CROSS JOIN stats
ORDER BY date
"""

result = con.execute(query).df()

print(result)

result.to_csv(
    base_dir / "reports" / "aws_anomalies.csv",
    index=False
)

con.close()

print("Anomaly detection successful!")