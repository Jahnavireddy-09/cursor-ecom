import sqlite3
import pandas as pd
import os

DB = "ecom.db"

if not os.path.exists("synthetic_data"):
    print("Run generate_synthetic.py first!")
    exit()

conn = sqlite3.connect(DB)
cur = conn.cursor()

cur.executescript("""
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS reviews;

CREATE TABLE products (
  product_id INTEGER PRIMARY KEY,
  name TEXT,
  category TEXT,
  price REAL,
  created_at TEXT
);

CREATE TABLE customers (
  customer_id INTEGER PRIMARY KEY,
  first_name TEXT,
  last_name TEXT,
  email TEXT,
  signup_date TEXT
);

CREATE TABLE orders (
  order_id INTEGER PRIMARY KEY,
  customer_id INTEGER,
  order_date TEXT,
  total_amount REAL
);

CREATE TABLE order_items (
  order_item_id INTEGER PRIMARY KEY,
  order_id INTEGER,
  product_id INTEGER,
  quantity INTEGER,
  unit_price REAL
);

CREATE TABLE reviews (
  review_id INTEGER PRIMARY KEY,
  product_id INTEGER,
  customer_id INTEGER,
  rating INTEGER,
  review_text TEXT,
  review_date TEXT
);
""")

# insert using pandas
def load(table, file):
    df = pd.read_csv(file)
    df.to_sql(table, conn, if_exists="append", index=False)
    print(f"Loaded {table}")

load("products", "synthetic_data/products.csv")
load("customers", "synthetic_data/customers.csv")
load("orders", "synthetic_data/orders.csv")
load("order_items", "synthetic_data/order_items.csv")
load("reviews", "synthetic_data/reviews.csv")

conn.commit()
conn.close()
print("DATABASE CREATED SUCCESSFULLY!")