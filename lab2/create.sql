CREATE SCHEMA IF NOT EXISTS regular;

CREATE TABLE regular.customers (
    customer_id      SERIAL PRIMARY KEY,
    first_name       TEXT NOT NULL,
    last_name        TEXT NOT NULL,
    address          TEXT NOT NULL,
    email            TEXT NOT NULL,
    phone_number     TEXT NOT NULL
);

CREATE TABLE regular.suppliers (
    supplier_id      SERIAL PRIMARY KEY,
    supplier_name    TEXT NOT NULL,
    contact_name     TEXT NOT NULL,
    address          TEXT NOT NULL,
    phone_number     TEXT NOT NULL,
    email            TEXT NOT NULL
);

CREATE TABLE regular.products (
    product_id       SERIAL PRIMARY KEY,
    product_name     TEXT NOT NULL,
    category         TEXT NOT NULL,
    price            DECIMAL(10,2) NOT NULL,
    supplier_id      INT NOT NULL,
    FOREIGN KEY (supplier_id) REFERENCES regular.suppliers(supplier_id)
);

CREATE TABLE regular.orders (
    order_id         SERIAL PRIMARY KEY,
    order_date       DATE NOT NULL,
    customer_id      INT NOT NULL,
    total_price      DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES regular.customers(customer_id)
);

CREATE TABLE regular.order_items (
    order_item_id    SERIAL PRIMARY KEY,
    order_id         INT NOT NULL,
    product_id       INT NOT NULL,
    quantity         INT NOT NULL,
    price_at_purchase DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (order_id) REFERENCES regular.orders(order_id),
    FOREIGN KEY (product_id) REFERENCES regular.products(product_id)
);

CREATE TABLE regular.payments (
    payment_id       SERIAL PRIMARY KEY,
    order_id         INT NOT NULL,
    payment_method   TEXT NOT NULL,
    amount           DECIMAL(10,2) NOT NULL,
    transaction_status TEXT NOT NULL,
    FOREIGN KEY (order_id) REFERENCES regular.orders(order_id)
);

CREATE TABLE regular.shipments (
    shipment_id      SERIAL PRIMARY KEY,
    order_id         INT NOT NULL,
    shipment_date    DATE NOT NULL,
    carrier          TEXT NOT NULL,
    tracking_number  TEXT NOT NULL,
    delivery_date    DATE NOT NULL,
    shipment_status  TEXT NOT NULL,
    FOREIGN KEY (order_id) REFERENCES regular.orders(order_id)
);

CREATE TABLE regular.reviews (
    review_id        SERIAL PRIMARY KEY,
    product_id       INT NOT NULL,
    customer_id      INT NOT NULL,
    rating           INT NOT NULL,
    review_text      TEXT NOT NULL,
    review_date      DATE NOT NULL,
    FOREIGN KEY (product_id) REFERENCES regular.products(product_id),
    FOREIGN KEY (customer_id) REFERENCES regular.customers(customer_id)
);
