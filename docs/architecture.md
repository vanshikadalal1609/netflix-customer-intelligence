# Architecture

```text
CSV source tables
  ├── Streamlit data layer → executive and SQL-style analytics
  ├── Churn pipeline → churn probabilities → risk table
  ├── Historical feature builder (cutoff 2025-09-30)
  │     └── CLV v2 regressor → six-month future revenue
  └── Segmentation preprocessor → KMeans → cluster profiles
```

## Runtime boundaries
- Serialized artifacts require scikit-learn 1.6.1.
- CLV feature builder and model input schema must remain aligned.
- Dataset files are local; no external Netflix service is called.
- This is an analytical portfolio demo, not a production customer platform.
