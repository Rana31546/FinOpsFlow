import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="FinOpsFlow",
    page_icon="☁️",
    layout="wide"
)

st.title("☁️ FinOpsFlow Dashboard")
st.caption("Multi-Cloud Cost Analytics | Simulated Data")

base_dir = Path(__file__).resolve().parent

aws = pd.read_csv(
    base_dir / "reports" / "aws_cost_report.csv"
)

azure = pd.read_csv(
    base_dir / "reports" / "azure_cost_report.csv"
)

aws["provider"] = "AWS"
azure["provider"] = "Azure"

data = pd.concat([aws, azure], ignore_index=True)

st.sidebar.header("Filters")

provider = st.sidebar.selectbox(
    "Cloud Provider",
    ["All", "AWS", "Azure"]
)

currency = st.sidebar.selectbox(
    "Currency",
    sorted(data["currency"].unique())
)

data = data[data["currency"] == currency]

if provider != "All":
    data = data[data["provider"] == provider]

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Cloud Cost",
    f"{currency} {data['total_cost'].sum():,.2f}"
)

col2.metric(
    "Cloud Providers",
    data["provider"].nunique()
)

col3.metric(
    "Total Services",
    len(data)
)

st.subheader("Service-Wise Cloud Cost")

fig = px.bar(
    data,
    x="service",
    y="total_cost",
    color="provider",
    barmode="group"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Cloud Cost Distribution")

pie = px.pie(
    data,
    names="provider",
    values="total_cost",
    hole=0.4
)

st.plotly_chart(pie, use_container_width=True)

st.subheader("Detailed Cost Report")

st.dataframe(data, use_container_width=True)

st.download_button(
    "Download Cost Report",
    data.to_csv(index=False),
    "cloud_cost_report.csv",
    "text/csv"
) 
st.divider()

st.subheader("Cloud Cost Anomaly Detection")

anomaly_file = base_dir / "reports" / "aws_anomalies.csv"

if anomaly_file.exists():
    anomalies = pd.read_csv(anomaly_file)

    st.metric("Anomaly Report Records", len(anomalies))

    st.dataframe(anomalies, width="stretch")

    st.download_button(
        "Download Anomaly Report",
        anomalies.to_csv(index=False),
        "aws_anomalies.csv",
        "text/csv"
    )
else:
    st.warning("Anomaly report not found.")
   
    
    st.divider()

st.subheader("Cloud Cost Anomaly Detection")

anomaly_file = base_dir / "reports" / "aws_anomalies.csv"

if anomaly_file.exists():
    anomalies = pd.read_csv(anomaly_file)

    st.metric("Anomaly Report Records", len(anomalies))

    st.dataframe(anomalies, width="stretch")

       st.download_button(
        "Download Anomaly Report",
        anomalies.to_csv(index=False),
        "aws_anomalies.csv",
        "text/csv",
        key="anomaly_report_download_133"
    )
else:
    st.warning("Anomaly report not found.")