import duckdb
from pathlib import Path

base_dir = Path(__file__).resolve().parent.parent
reports_dir = base_dir / "reports"
reports_dir.mkdir(exist_ok=True)

con = duckdb.connect(
    str(base_dir / "database" / "finopsflow.duckdb"),
    read_only=True
)

aws = con.execute("""
    SELECT "lineItem/ProductCode" AS service,
           Currency AS currency,
           ROUND(SUM("lineItem/UnblendedCost"), 2)
           AS total_cost
    FROM aws_billing
    GROUP BY service, currency
    ORDER BY total_cost DESC
""").df()

azure = con.execute("""
    SELECT ServiceName AS service,
           BillingCurrency AS currency,
           ROUND(SUM(CostInBillingCurrency), 2)
           AS total_cost
    FROM azure_billing
    GROUP BY service, currency
    ORDER BY total_cost DESC
""").df()

aws.to_csv(
    reports_dir / "aws_cost_report.csv",
    index=False
)

azure.to_csv(
    reports_dir / "azure_cost_report.csv",
    index=False
)

con.close()

print("AWS cost report generated!")
print("Azure cost report generated!")
print("FinOpsFlow reports successful!")