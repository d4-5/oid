SELECT
    p.product_name,
    p.category,
    EXTRACT(YEAR FROM o.order_date) AS year,
    EXTRACT(MONTH FROM o.order_date) AS month,
    SUM(oi.quantity * oi.price_at_purchase) AS monthly_sales
FROM regular.order_items oi
JOIN regular.orders o
    ON oi.order_id = o.order_id
JOIN regular.products p
    ON oi.product_id = p.product_id
GROUP BY p.product_name, p.category, year, month
ORDER BY year, month, monthly_sales DESC;

SELECT
    dp.product_name,
    dp.category,
    dd.year,
    dd.month,
    SUM(foi.total_price) AS monthly_sales
FROM star.fact_order_items foi
JOIN star.dim_product dp
    ON foi.product_id = dp.product_id
JOIN star.dim_date dd
    ON foi.date_id = dd.date_id
GROUP BY dp.product_name, dp.category, dd.year, dd.month
ORDER BY dd.year, dd.month, monthly_sales DESC;

SELECT
    dp.product_name,
    dc.category_name,
    dd.year,
    dd.month,
    SUM(foi.total_price) AS monthly_sales
FROM snowflake.fact_order_items foi
JOIN snowflake.dim_product dp
    ON foi.product_id = dp.product_id
JOIN snowflake.dim_category dc
    ON dp.category_id = dc.category_id
JOIN snowflake.dim_date dd
    ON foi.date_id = dd.date_id
GROUP BY
    dp.product_name,
    dc.category_name,
    dd.year,
    dd.month
ORDER BY
    dd.year,
    dd.month,
    monthly_sales DESC;

SELECT
    c.first_name || ' ' || c.last_name AS customer_name,
    SUM(oi.quantity * oi.price_at_purchase) AS total_spent
FROM regular.order_items oi
JOIN regular.orders o
    ON oi.order_id = o.order_id
JOIN regular.customers c
    ON o.customer_id = c.customer_id
GROUP BY customer_name
ORDER BY total_spent DESC
LIMIT 10;

SELECT
    dc.first_name || ' ' || dc.last_name AS customer_name,
    SUM(foi.total_price) AS total_spent
FROM star.fact_order_items foi
JOIN star.dim_customer dc
    ON foi.customer_id = dc.customer_id
GROUP BY customer_name
ORDER BY total_spent DESC
LIMIT 10;

SELECT
    dc.first_name || ' ' || dc.last_name AS customer_name,
    SUM(foi.total_price) AS total_spent
FROM snowflake.fact_order_items foi
JOIN snowflake.dim_customer dc
    ON foi.customer_id = dc.customer_id
GROUP BY customer_name
ORDER BY total_spent DESC
LIMIT 10;