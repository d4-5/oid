INSERT INTO snowflake.dim_category (category_name)
SELECT DISTINCT
    p.category
FROM regular.products p;

INSERT INTO snowflake.dim_supplier (supplier_name, contact_name, address, phone_number, email)
SELECT DISTINCT
    s.supplier_name,
    s.contact_name,
    s.address,
    s.phone_number,
    s.email
FROM regular.suppliers s;

INSERT INTO snowflake.dim_product (product_name, category_id)
SELECT DISTINCT
    p.product_name,
    c.category_id
FROM regular.products p
JOIN snowflake.dim_category c
    ON p.category = c.category_name;

INSERT INTO snowflake.dim_customer (first_name, last_name, address, email, phone_number)
SELECT DISTINCT
    cu.first_name,
    cu.last_name,
    cu.address,
    cu.email,
    cu.phone_number
FROM regular.customers cu;

INSERT INTO snowflake.dim_date (day, month, year)
SELECT DISTINCT
    EXTRACT(DAY FROM o.order_date)::INT AS day,
    EXTRACT(MONTH FROM o.order_date)::INT AS month,
    EXTRACT(YEAR FROM o.order_date)::INT AS year
FROM regular.orders o;

INSERT INTO snowflake.fact_order_items (
    product_id,
    customer_id,
    supplier_id,
    date_id,
    quantity,
    price_at_purchase,
    total_price
)
SELECT
    dp.product_id,
    dc.customer_id,
    ds.supplier_id,
    dd.date_id,
    oi.quantity,
    oi.price_at_purchase,
    (oi.quantity * oi.price_at_purchase) AS total_price
FROM regular.order_items oi
JOIN regular.orders o
    ON oi.order_id = o.order_id
JOIN regular.customers c
    ON c.customer_id = o.customer_id
JOIN regular.products p
    ON oi.product_id = p.product_id
JOIN regular.suppliers s
    ON s.supplier_id = p.supplier_id
JOIN snowflake.dim_date dd
    ON EXTRACT(DAY FROM o.order_date) = dd.day
   AND EXTRACT(MONTH FROM o.order_date) = dd.month
   AND EXTRACT(YEAR FROM o.order_date) = dd.year
JOIN snowflake.dim_customer dc
    ON dc.first_name = c.first_name
    AND dc.last_name = c.last_name
    AND dc.address = c.address
    AND dc.email = c.email
    AND dc.phone_number = c.phone_number
JOIN snowflake.dim_category cat
    ON cat.category_name = p.category
JOIN snowflake.dim_product dp
    ON dp.product_name = p.product_name
    AND dp.category_id = cat.category_id
JOIN snowflake.dim_supplier ds
    ON ds.supplier_name = s.supplier_name
    AND ds.contact_name = s.contact_name
    AND ds.address = s.address
    AND ds.phone_number = s.phone_number
    AND ds.email = s.email;
