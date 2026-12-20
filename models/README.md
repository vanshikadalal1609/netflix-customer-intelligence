# Local model artifacts

The Streamlit dashboard and `scripts/verify_runtime.py` expect the following serialized artifacts in this directory:

- `churn_model.joblib`
- `clv_model_v2_six_month_revenue.joblib`
- `segmentation_model.joblib`
- `segmentation_preprocessor.joblib`

Artifacts were serialized with scikit-learn 1.6.1. The full model bundle is included in the separate project submission ZIP and is not committed to this public source repository. Do not load untrusted joblib/pickle files.
