import sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from clv_features import build_future_revenue_target

def test_future_target_filters_status_and_dates():
    payments = pd.DataFrame({
        "customer_id": ["a", "a", "a", "b"],
        "payment_date": ["2025-10-01", "2025-09-30", "2026-04-01", "2025-12-01"],
        "payment_status": ["Success", "Success", "Success", "Failed"],
        "amount": [10.0, 20.0, 30.0, 40.0],
    })
    assert build_future_revenue_target(payments).to_dict() == {"a": 10.0}
