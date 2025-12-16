COPY regular.customers (customer_id, first_name, last_name, address, email, phone_number)
FROM 'C:\csv\customers.csv'
DELIMITER ','
CSV HEADER;

COPY regular.suppliers (supplier_id, supplier_name, contact_name, address, phone_number, email)
FROM 'C:\csv\suppliers.csv'
DELIMITER ','
CSV HEADER;

COPY regular.products (product_id, product_name, category, price, supplier_id)
FROM 'C:\csv\products.csv'
DELIMITER ','
CSV HEADER;

COPY regular.orders (order_id, order_date, customer_id, total_price)
FROM 'C:\csv\orders.csv'
DELIMITER ','
CSV HEADER;

COPY regular.order_items (order_item_id, order_id, product_id, quantity, price_at_purchase)
FROM 'C:\csv\order_items.csv'
DELIMITER ','
CSV HEADER;

COPY regular.payments (payment_id, order_id, payment_method, amount, transaction_status)
FROM 'C:\csv\payment.csv'
DELIMITER ','
CSV HEADER;

COPY regular.shipments (shipment_id, order_id, shipment_date, carrier, tracking_number, delivery_date, shipment_status)
FROM 'C:\csv\shipments.csv'
DELIMITER ','
CSV HEADER;

COPY regular.reviews (review_id, product_id, customer_id, rating, review_text, review_date)
FROM 'C:\csv\reviews.csv'
DELIMITER ','
CSV HEADER;
