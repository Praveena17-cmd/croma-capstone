-- Q1 Rows kept per source and week
SELECT source, week, COUNT(*) AS kept_rows
FROM sales
GROUP BY source, week
ORDER BY source, week;

-- Q2 Totals with rates beside them, per source (uses WITH)
WITH totals AS (
    SELECT source,
           SUM(gross_inr) AS gross_inr,
           SUM(discount_inr) AS discount_inr,
           SUM(net_inr) AS net_inr,
           COUNT(DISTINCT order_id) AS orders,
           COUNT(DISTINCT week) AS active_weeks
    FROM sales
    GROUP BY source
)
SELECT source,
       ROUND(net_inr) AS net_inr,
       orders,
       active_weeks,
       ROUND(100.0 * discount_inr / gross_inr, 1) AS discount_rate_pct,
       ROUND(net_inr / orders) AS net_per_order_inr,
       ROUND(net_inr / active_weeks) AS net_per_active_week_inr
FROM totals
ORDER BY net_inr DESC;

-- Q3 Sources that sold in at least 4 weeks (GROUP BY with HAVING)
SELECT source, COUNT(DISTINCT week) AS active_weeks
FROM sales
GROUP BY source
HAVING COUNT(DISTINCT week) >= 4;

-- Q4 Join check: kept rows, rows joined to active products, rows joined to all product rows
SELECT
    (SELECT COUNT(*) FROM sales) AS kept_rows,
    (SELECT COUNT(*) FROM sales s JOIN products p ON s.sku = p.sku AND p.active = '1') AS joined_active_only,
    (SELECT COUNT(*) FROM sales s JOIN products p ON s.sku = p.sku) AS joined_all_product_rows;

    -- Q5 Net revenue by category (active products only)
SELECT p.category, ROUND(SUM(s.net_inr)) AS net_inr
FROM sales s
JOIN products p ON s.sku = p.sku AND p.active = '1'
GROUP BY p.category
ORDER BY SUM(s.net_inr) DESC;

-- Q6 Weekly net revenue per source (for the dashboard trend)
SELECT source, week, ROUND(SUM(net_inr)) AS net_inr
FROM sales
GROUP BY source, week
ORDER BY source, week;