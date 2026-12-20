# Validation evidence

- `runtime_smoke_test.json` records the Google Colab model-load and inference smoke test under scikit-learn 1.6.1.
- `model_validation_metrics.json` records available churn, revenue and segmentation evaluation results.
- Churn metrics were calculated on all available labelled rows; independent holdout status is unverified.
- Revenue metrics use a random customer-level holdout and do not establish temporal generalization.
- Segmentation silhouette is modest; treat cluster profiles as exploratory.
