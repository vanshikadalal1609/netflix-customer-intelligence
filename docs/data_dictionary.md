# Data dictionary

| File | Purpose | Key fields |
|---|---|---|
| customers.csv | Customer profile | customer_id, age, country |
| payments.csv | Payment events | payment_id, customer_id, payment_date, amount, payment_status |
| subscriptions.csv | Subscription history | subscription_id, customer_id, plan_id |
| subscription_plans.csv | Plan catalogue | plan_id, plan_name |
| viewing_activity.csv | Viewing sessions | viewing_id, customer_id, viewing_date, watch_duration_minutes |
| content.csv | Content catalogue | content_id, title, genre |
| support_tickets.csv | Support interactions | ticket_id, customer_id, ticket_date |
| customer_feedback.csv | Feedback | feedback_id, customer_id, rating |
| churn_labels.csv | Churn outcome | customer_id, churned |
| customer_features.csv | Prepared customer features | customer_id, engagement_score |
| model_dataset.csv | Churn model data | customer_id, predictors, churned |

CLV v2 target is successful payment revenue from 2025-10-01 to 2026-03-31. Its predictors use records through 2025-09-30.
