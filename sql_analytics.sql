-- Starter SQL analytics (PostgreSQL / DuckDB with minor date-function adjustments)

-- Payment status mix
SELECT payment_status, COUNT(*) AS payment_count, SUM(amount) AS amount
FROM payments GROUP BY payment_status ORDER BY payment_count DESC;

-- Monthly successful revenue
SELECT DATE_TRUNC('month', CAST(payment_date AS DATE)) AS payment_month,
       SUM(amount) AS successful_revenue
FROM payments
WHERE LOWER(payment_status) = 'success'
GROUP BY 1 ORDER BY 1;

-- Subscription counts by plan
SELECT p.plan_name, COUNT(DISTINCT s.subscription_id) AS subscriptions,
       AVG(s.monthly_price) AS average_monthly_price
FROM subscriptions s LEFT JOIN subscription_plans p USING (plan_id)
GROUP BY p.plan_name ORDER BY subscriptions DESC;

-- Top content by watch time
SELECT c.title, SUM(v.watch_duration_minutes) AS watch_minutes, COUNT(*) AS sessions
FROM viewing_activity v LEFT JOIN content c USING (content_id)
GROUP BY c.title ORDER BY watch_minutes DESC LIMIT 20;

-- Support tickets by category and status
SELECT issue_category, ticket_status, COUNT(*) AS ticket_count
FROM support_tickets GROUP BY issue_category, ticket_status
ORDER BY ticket_count DESC;
