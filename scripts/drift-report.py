import pandas as pd
from evidently.report import Report
from evidently.metric_preset import DataDriftPreset

features = [
    "tenure_months",
    "monthly_charges",
    "contract",
    "internet_service",
    "support_calls"
]

reference = pd.read_csv("data/churn_v1.csv")[features]
current = pd.read_csv("data/churn_v2.csv").rename(columns={"monthly_fee": "monthly_charges"})[features].copy()

# Simulate intentional data drift
current["monthly_charges"] = (
    current["monthly_charges"] + 80
).clip(upper=1000)

current["tenure_months"] = (
    current["tenure_months"] + 30
).clip(upper=120)

current["support_calls"] = (
    current["support_calls"] + 10
).clip(upper=50)

report = Report(metrics=[DataDriftPreset()])
report.run(reference_data=reference, current_data=current)
report.save_html("artifacts/drift_report.html")

print("Drift report generated successfully!")
