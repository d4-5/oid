import psycopg2
import random

DB_HOST = "localhost"
DB_NAME = "lab2"
DB_USER = "user1"
DB_PASS = "1234"

NUM_ROWS = 2_000_000
BATCH_SIZE = 10_000

conn = psycopg2.connect(host=DB_HOST, dbname=DB_NAME, user=DB_USER, password=DB_PASS)
cur = conn.cursor()

cur.execute("SELECT order_id FROM regular.orders")
order_ids = [row[0] for row in cur.fetchall()]

cur.execute("SELECT product_id, price FROM regular.products")
products = cur.fetchall()

for i in range(1, NUM_ROWS + 1):
    order_id = random.choice(order_ids)
    product_id, price_at_purchase = random.choice(products)
    quantity = random.randint(1, 10)

    cur.execute(
        """
        INSERT INTO regular.order_items (order_id, product_id, quantity, price_at_purchase)
        VALUES (%s, %s, %s, %s)
    """,
        (order_id, product_id, quantity, price_at_purchase),
    )

    if i % BATCH_SIZE == 0:
        conn.commit()
        print(f"Inserted {i} / {NUM_ROWS} rows...")

conn.commit()
cur.close()
conn.close()
