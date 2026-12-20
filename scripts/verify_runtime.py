"""Smoke-test serialized model compatibility and inference in pinned environment."""
from pathlib import Path
import sys, json, warnings
import numpy as np
import pandas as pd
import sklearn
import joblib

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from clv_features import build_clv_features
EXPECTED="1.6.1"
if sklearn.__version__ != EXPECTED:
    raise RuntimeError(f"Expected scikit-learn {EXPECTED}, found {sklearn.__version__}")
DATA, MODELS, REPORTS=ROOT/"cleaned_data", ROOT/"models", ROOT/"reports"
def csv(name): return pd.read_csv(DATA/name)
def load(name):
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        obj=joblib.load(MODELS/name)
    if any("Trying to unpickle estimator" in str(w.message) for w in caught):
        raise RuntimeError(f"Version warning loading {name}")
    return obj
result={"sklearn_version":sklearn.__version__,"models":{},"status":"PASS"}
churn=load("churn_model.joblib")
frame=csv("model_dataset.csv")
cols=list(churn.feature_names_in_)
x=frame[cols].head(100)
p=churn.predict_proba(x)[:,list(churn.classes_).index(1)]
if not np.isfinite(p).all(): raise ValueError("Invalid churn probabilities")
result["models"]["churn"]={"status":"PASS","rows":len(x),"features":len(cols)}
clv=load("clv_model_v2_six_month_revenue.joblib")
features=build_clv_features(csv("customers.csv"),csv("payments.csv"),csv("subscriptions.csv"),csv("viewing_activity.csv"),csv("support_tickets.csv"))
cols=list(clv.feature_names_in_); x=features[cols].head(100); pred=clv.predict(x)
if not np.isfinite(pred).all(): raise ValueError("Invalid revenue predictions")
result["models"]["clv_v2"]={"status":"PASS","rows":len(x),"features":len(cols)}
pre,km=load("segmentation_preprocessor.joblib"),load("segmentation_model.joblib")
seg=csv("customer_features.csv"); cols=list(pre.feature_names_in_); seg=seg.dropna(subset=cols).head(100)
labels=km.predict(pre.transform(seg[cols]))
result["models"]["segmentation"]={"status":"PASS","rows":len(seg),"features":len(cols),"clusters":sorted(int(v) for v in np.unique(labels))}
REPORTS.mkdir(exist_ok=True)
(REPORTS/"runtime_smoke_test.json").write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
