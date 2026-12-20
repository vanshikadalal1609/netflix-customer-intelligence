# Model card

## Churn classifier
- Intended use: portfolio demonstration of customer churn risk scoring.
- Inputs: 23 customer-level features.
- Output: estimated churn probability and configurable alert threshold.
- Recorded retrospective metrics: accuracy 0.6624, precision 0.3917, recall 0.6449, F1 0.4874, ROC-AUC 0.7232, PR-AUC 0.4726.
- Limitation: these metrics were calculated on all available labelled rows; independent holdout status is unverified.

## Six-month future revenue (CLV v2)
- Target: successful payment revenue from 2025-10-01 through 2026-03-31.
- Feature cutoff: records on or before 2025-09-30.
- Estimator: Extra Trees Regressor.
- Random customer holdout: MAE 4.1404, RMSE 16.0608, R² 0.7416.
- Limitation: random customer holdout does not establish temporal generalization. This is not discounted multi-year customer lifetime value.

## Segmentation
- Method: preprocessing pipeline and KMeans, three clusters.
- Rows: 2,488 complete records; silhouette 0.2119.
- Limitation: modest separation; treat clusters as exploratory.

## Responsible use
The supplied dataset is a Netflix-themed portfolio dataset, not a live Netflix customer database. Demographic and geographic features may encode proxy effects. Do not use scores as the sole basis for adverse decisions. SHAP explanations are not validated in this release.
