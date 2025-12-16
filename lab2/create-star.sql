CREATE SCHEMA IF NOT EXISTS star;

CREATE TABLE star.dim_product (
    product_id      SERIAL PRIMARY KEY,
    product_name    TEXT NOT NULL,
    category        TEXT NOT NULL
);

CREATE TABLE star.dim_customer (
    customer_id     SERIAL PRIMARY KEY,
    first_name      TEXT NOT NULL,
    last_name       TEXT NOT NULL,
    address         TEXT NOT NULL,
    email           TEXT NOT NULL,
    phone_number    TEXT NOT NULL
);

CREATE TABLE star.dim_supplier (
    supplier_id     SERIAL PRIMARY KEY,
    supplier_name   TEXT NOT NULL,
    contact_name    TEXT NOT NULL,
    address         TEXT NOT NULL,
    phone_number    TEXT NOT NULL,
    email           TEXT NOT NULL
);

CREATE TABLE star.dim_date (
    date_id         SERIAL PRIMARY KEY,
    day             INT NOT NULL,
    month           INT NOT NULL,
    year            INT NOT NULL
);

CREATE TABLE star.fact_order_items (
    order_item_id      SERIAL PRIMARY KEY,
    product_id         INT NOT NULL,
    customer_id        INT NOT NULL,
    supplier_id        INT NOT NULL,
    date_id            INT NOT NULL,
    quantity           INT NOT NULL,
    price_at_purchase  DECIMAL(10,2) NOT NULL,
    total_price        DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (product_id) REFERENCES star.dim_product(product_id),
    FOREIGN KEY (customer_id) REFERENCES star.dim_customer(customer_id),
    FOREIGN KEY (supplier_id) REFERENCES star.dim_supplier(supplier_id),
    FOREIGN KEY (date_id) REFERENCES star.dim_date(date_id)
);
