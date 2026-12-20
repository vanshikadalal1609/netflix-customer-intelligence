# Release notes

## Portfolio release
- Added Streamlit dashboard source with executive, data explorer, churn, revenue, segmentation and governance sections.
- Added reusable historical-only six-month revenue feature builder.
- Added data validation and model runtime smoke-test scripts.
- Added unit tests, SQL examples, model card, architecture, deployment and security documentation.
- Recorded Colab model smoke-test evidence under scikit-learn 1.6.1.

## Known limitations
- The public Git repository contains source and documentation; prepared data and serialized model binaries are distributed separately in the project ZIP.
- Independent churn holdout validation is not established.
- Temporal revenue validation is still recommended.
- Segmentation separation is modest.
- Full browser QA and public dashboard deployment are not claimed.
