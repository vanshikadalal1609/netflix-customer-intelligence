# Deployment

## Local
1. Use Python 3.11 and create a virtual environment.
2. Install dependencies with `pip install -r requirements.txt`.
3. Place the project CSV files under `cleaned_data/` and model artifacts under `models/`.
4. Run `python scripts/validate_data.py`, `pytest -q`, and `python scripts/verify_runtime.py`.
5. Launch with `streamlit run app/streamlit_app.py`.

## Container
`docker build -t netflix-customer-intelligence .`
`docker run --rm -p 8501:8501 netflix-customer-intelligence`

## Before public deployment
Complete browser QA, temporal model validation, subgroup evaluation, authentication, access control, monitoring, rollback and artifact versioning. Never expose customer-level data publicly.
