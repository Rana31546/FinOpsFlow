import duckdb
from pathlib import Path

base_dir = Path(__file__).resolve().parent.parent

con = duckdb.connect(
    str(base_dir / "database" / "finopsflow.duckdb"),
    read_only=True
)

print("\n--- AWS Total Cost ---")

print(con.execute("""
    SELECT Currency,
           ROUND(SUM("lineItem/UnblendedCost"), 2) AS total_cost
    FROM aws_billing
    GROUP BY Currency
""").df())

print("\n--- Azure Total Cost ---")

print(con.execute("""
    SELECT BillingCurrency,
           ROUND(SUM(CostInBillingCurrency), 2) AS total_cost
    FROM azure_billing
    GROUP BY BillingCurrency
""").df())

print("\n--- AWS Service Wise Cost ---")

print(con.execute("""
    SELECT "lineItem/ProductCode" AS service,
           Currency,
           ROUND(SUM("lineItem/UnblendedCost"), 2) AS total_cost
    FROM aws_billing
    GROUP BY service, Currency
    ORDER BY total_cost DESC
""").df())

print("\n--- Azure Service Wise Cost ---")

print(con.execute("""
    SELECT ServiceName AS service,
           BillingCurrency,
           ROUND(SUM(CostInBillingCurrency), 2) AS total_cost
    FROM azure_billing
    GROUP BY service, BillingCurrency
    ORDER BY total_cost DESC
""").df())

con.close()

print("\nFinOpsFlow cost analysis successful!")