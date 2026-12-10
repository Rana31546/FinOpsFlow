import pandas as pd
import numpy as np
from pathlib import Path

rng = np.random.default_rng(42)
rows = 10000

data_dir = Path(__file__).resolve().parent.parent / "data"
data_dir.mkdir(exist_ok=True)

# Generate mock AWS billing data
aws = pd.DataFrame({
    "lineItem/UsageStartDate": rng.choice(
        pd.date_range("2026-11-01", periods=30), rows
    ),
    "lineItem/UsageAccountId": rng.choice(
        ["AWS001", "AWS002", "AWS003"], rows
    ),
    "lineItem/ProductCode": rng.choice(
        ["AmazonEC2", "AmazonS3", "AmazonRDS"], rows
    ),
    "lineItem/UnblendedCost": rng.uniform(
        1, 100, rows
    ).round(2),
    "Currency": "USD"
})

# Generate mock Azure billing data
azure = pd.DataFrame({
    "Date": rng.choice(
        pd.date_range("2026-11-01", periods=30), rows
    ),
    "SubscriptionId": rng.choice(
        ["AZ001", "AZ002", "AZ003"], rows
    ),
    "ServiceName": rng.choice(
        ["Virtual Machines", "Storage", "SQL Database"], rows
    ),
    "CostInBillingCurrency": rng.uniform(
        1, 100, rows
    ).round(2),
    "BillingCurrency": "USD"
})

# Save datasets
aws.to_csv(data_dir / "aws_billing.csv", index=False)
azure.to_csv(data_dir / "azure_billing.csv", index=False)

print("AWS dataset created:", len(aws), "records")
print("Azure dataset created:", len(azure), "records")
print("FinOpsFlow data generation successful!")