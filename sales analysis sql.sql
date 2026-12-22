USE sales_analytics;

-- 1. Is all the data there?
SELECT COUNT(*) AS orders, MIN(order_date) AS first_date,
       MAX(order_date) AS last_date
FROM sales;

-- 2. Net revenue by region, excluding returns
SELECT region,
       ROUND(SUM(quantity * unit_price * (1 - discount))) AS net_revenue
FROM sales
WHERE returned = 0
GROUP BY region
ORDER BY net_revenue DESC;

-- 3. Return rate by category
SELECT category, ROUND(AVG(returned) * 100, 1) AS return_rate_pct
FROM sales
GROUP BY category
ORDER BY return_rate_pct DESC;

-- 4. Net revenue by channel
SELECT channel,
       ROUND(SUM(quantity * unit_price * (1 - discount))) AS net_revenue
FROM sales
WHERE returned = 0
GROUP BY channel
ORDER BY net_revenue DESC;

-- 6. Return rate by region and category
SELECT region, category,
       COUNT(*) AS orders,
       SUM(returned) AS returns_count,
       ROUND(AVG(returned) * 100, 1) AS return_rate_pct
FROM sales
GROUP BY region, category
ORDER BY region, return_rate_pct DESC;

USE sales_analytics;
SELECT COUNT(*) FROM dim_date;

USE sales_analytics;

CREATE OR REPLACE VIEW fact_sales AS
SELECT order_id, order_date, region, category, channel, sales_rep,
       quantity, unit_price, discount, returned,
       quantity * unit_price * (1 - discount) AS net_revenue
FROM sales;

CREATE OR REPLACE VIEW dim_region AS SELECT DISTINCT region FROM sales;
CREATE OR REPLACE VIEW dim_category AS SELECT DISTINCT category FROM sales;
CREATE OR REPLACE VIEW dim_channel AS SELECT DISTINCT channel FROM sales;
CREATE OR REPLACE VIEW dim_sales_rep AS SELECT DISTINCT sales_rep FROM sales;

CREATE OR REPLACE VIEW dim_date AS
WITH RECURSIVE d AS (
    SELECT DATE('2025-01-01') AS full_date
    UNION ALL
    SELECT full_date + INTERVAL 1 DAY FROM d
    WHERE full_date < '2026-12-31'
)
SELECT full_date, YEAR(full_date) AS year_no,
       MONTH(full_date) AS month_no, MONTHNAME(full_date) AS month_name
FROM d;

SELECT COUNT(*) FROM dim_date;