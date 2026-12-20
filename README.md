# Netflix Customer Intelligence & AI Analytics Copilot

An end-to-end **customer analytics and machine learning portfolio project** built with Python, Pandas, Scikit-learn, SQL and Streamlit. The project uses a Netflix-themed sample dataset to explore customer churn, engagement, segmentation and future payment revenue.

> **Project disclaimer:** This is an independent portfolio project using a Netflix-themed dataset. It is not affiliated with Netflix and does not connect to Netflix systems.

## Business objective

Bring customer, subscription, payment, viewing, support and feedback signals into one analytics workflow to help understand customer behavior and identify potential churn risk.

## Key capabilities

- **Churn intelligence:** scores customer churn risk using a saved classification pipeline.
- **Customer segmentation:** groups customers into three exploratory behavioral clusters.
- **Six-month revenue forecast:** predicts successful payment revenue over a defined six-month future window using a rebuilt model (CLV v2).
- **Business analytics:** explores subscriptions, payments, viewing activity and customer support.
- **Interactive dashboard:** Streamlit app with executive overview, churn, revenue, segmentation, business analytics and model governance sections.
- **Validation and documentation:** data checks, model smoke tests, unit tests, model card and deployment notes.

## Technology stack

Python · Pandas · NumPy · Scikit-learn · Streamlit · Plotly · SQL · Joblib · Pytest · GitHub Actions

## Project structure

```text
Netflix_Customer_Intelligence/
├── app/                 # Streamlit dashboard
├── cleaned_data/        # Prepared datasets
├── docs/                # Architecture, data dictionary and deployment notes
├── models/              # Saved model artifacts
├── reports/             # Metrics and validation evidence
├── scripts/             # Data and runtime validation
├── src/                 # Reusable feature engineering
├── tests/               # Unit tests
├── requirements.txt
├── MODEL_CARD.md
└── TESTING.md
```

## Setup and run

Use Python 3.10–3.12. The serialized model artifacts were created with **scikit-learn 1.6.1**; use the pinned dependency in `requirements.txt`.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt

python scripts/validate_data.py
pytest -q
python scripts/verify_runtime.py

streamlit run app/streamlit_app.py
```

Open the dashboard at `http://localhost:8501`.

## Runtime verification recorded in Google Colab

The submitted runtime smoke test completed with status **PASS** under scikit-learn 1.6.1:

| Model | Features | Rows smoke-tested | Status |
|---|---:|---:|---|
| Churn classifier | 23 | 100 | PASS |
| Six-month revenue forecast (CLV v2) | 18 | 100 | PASS |
| Segmentation pipeline | 8 | 100 | PASS |

This verifies that the saved artifacts load and return predictions. It does **not** establish independent predictive performance or full browser-based QA of every dashboard control.

## Evaluation notes and limitations

- Churn metrics in the project report were calculated on all available labelled rows; independent untouched holdout performance has not been established.
- The revenue model predicts successful payment revenue for a six-month future window. It is **not** a discounted multi-year customer lifetime value model.
- The recorded revenue evaluation used a random customer-level holdout; temporal cohort validation is still recommended.
- Segmentation separation is modest (recorded silhouette score approximately 0.212), so clusters should be treated as exploratory.
- SHAP explanations, live Netflix integration and public cloud deployment are not included in this release.
- The Streamlit server returned HTTP 200 in Colab; full browser QA of all dashboard interactions remains to be completed.

## Documentation

See `MODEL_CARD.md`, `TESTING.md`, `SECURITY.md` and the `docs/` directory for details.

## Dataset and responsible use

Review the dataset's provenance, license and sharing permissions before redistributing it or making the repository public. Do not commit credentials, API keys or private customer data.

## Author

**Vanshika Dalal** · GitHub: [@vanshikadalal1609](https://github.com/vanshikadalal1609)
