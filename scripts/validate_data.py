"""Validate expected local project CSVs. Missing optional data is reported, not hidden."""
from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "cleaned_data"
REQUIRED = {
    "customers.csv": ["customer_id"],
    "payments.csv": ["payment_id", "customer_id", "payment_date", "amount", "payment_status"],
    "subscriptions.csv": ["subscription_id", "customer_id", "plan_id"],
    "subscription_plans.csv": ["plan_id", "plan_name"],
    "viewing_activity.csv": ["viewing_id", "customer_id", "content_id"],
    "content.csv": ["content_id", "title"],
    "support_tickets.csv": ["ticket_id", "customer_id"],
    "customer_feedback.csv": ["feedback_id", "customer_id"],
    "churn_labels.csv": ["customer_id", "churned"],
    "customer_features.csv": ["customer_id"],
    "model_dataset.csv": ["customer_id", "churned"],
}
errors, report = [], {}
for filename, columns in REQUIRED.items():
    path = DATA / filename
    if not path.exists():
        errors.append(f"Missing file: {filename}")
        continue
    frame = pd.read_csv(path)
    missing = [column for column in columns if column not in frame]
    if missing:
        errors.append(f"{filename}: missing columns {missing}")
    report[filename] = {"rows": len(frame), "columns": len(frame.columns), "missing_columns": missing}
    if "customer_id" in frame and filename in {"customers.csv", "churn_labels.csv"}:
        if frame.customer_id.duplicated().any():
            errors.append(f"{filename}: duplicate customer_id values")
result = {"status": "PASS" if not errors else "FAIL", "files": report, "errors": errors}
out = ROOT / "reports" / "data_validation.json"
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps(result, indent=2))
print(json.dumps(result, indent=2))
if errors:
    raise SystemExit(1)
