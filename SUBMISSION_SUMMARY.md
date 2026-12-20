# Submission Summary

## Project
Netflix Customer Intelligence & AI Analytics Copilot — an independent Netflix-themed customer analytics portfolio project built with Python, Pandas, Scikit-learn, SQL and Streamlit.

## What was implemented
The project combines customer, subscription, payment, viewing activity, support and feedback data to support churn risk scoring, exploratory customer segmentation, six-month future successful-payment revenue forecasting, and interactive business analytics.

## Challenges addressed
- Google Colab working-directory and dependency installation issues.
- Compatibility between serialized model artifacts and scikit-learn versions; runtime was aligned to scikit-learn 1.6.1.
- Rebuilding the revenue forecasting pipeline with historical-only customer features.
- Reproducibility and artifact validation using dedicated scripts and smoke tests.

## Verification evidence
The supplied Colab runtime verification returned PASS:
- Churn model: 100-row smoke test, 23 input features.
- CLV v2 six-month revenue model: 100-row smoke test, 18 input features.
- Segmentation pipeline: 100-row smoke test, 8 input features; clusters 0, 1 and 2 observed.
- Streamlit server responded with HTTP 200 on port 8501.

These checks verify model loading and inference and a server response. They do not establish independent churn generalization, temporal revenue generalization, public deployment or complete browser QA.

## Interpretation and limitations
- The revenue target is successful payment revenue over a six-month future window, not conventional discounted multi-year customer lifetime value.
- Churn metrics calculated on all available labelled rows must not be presented as independent holdout metrics.
- Segmentation separation is modest; clusters are exploratory.
- SHAP explanations and live Netflix integration are not included.

## Links
- GitHub: https://github.com/vanshikadalal1609/netflix-customer-intelligence
- Google Colab notebook: https://colab.research.google.com/drive/1WUrZ4hNSQUB7NDH6LMNYknF1mBrVRKfT
- Local Streamlit launch: `streamlit run app/streamlit_app.py` (no public dashboard URL is currently available).
