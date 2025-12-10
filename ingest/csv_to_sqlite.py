#!/usr/bin/env python3
import sqlite3
import pandas as pd
import csv
import os

# Database path
db_path = 'data/ecom.db'

# Remove existing database if it exists
if os.path.exists(db_path):
    os.remove(db_path)

# Create connection
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Enable foreign keys
cursor.execute('PRAGMA foreign_keys = ON')

# Create tables
cursor.execute('''
CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    sku TEXT NOT NULL,
    name TEXT NOT NULL,
    category TEXT,
    price REAL,
    stock_qty INTEGER
)
''')

cursor.execute('''
CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT NOT NULL,
    signup_date TEXT,
    country TEXT
)
''')

cursor.execute('''
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    order_date TEXT,
    status TEXT,
    total_amount REAL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
)
''')

cursor.execute('''
CREATE TABLE order_items (
    item_id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER,
    unit_price REAL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
)
''')

cursor.execute('''
CREATE TABLE reviews (
    review_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    rating INTEGER,
    review_date TEXT,
    comment TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
)
''')

conn.commit()

# Load and insert data
csv_files = [
    ('data/products.csv', 'products'),
    ('data/customers.csv', 'customers'),
    ('data/orders.csv', 'orders'),
    ('data/order_items.csv', 'order_items'),
    ('data/reviews.csv', 'reviews')
]

for csv_file, table_name in csv_files:
    # Handle CSV parsing - special handling for reviews.csv with unquoted commas in comments
    if table_name == 'reviews':
        df_rows = []
        with open(csv_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            headers = lines[0].strip().split(',')
            for line in lines[1:]:
                parts = line.strip().split(',')
                # Combine all parts after the 5th field (comment field) back together
                if len(parts) > 6:
                    row = {
                        headers[0]: parts[0],
                        headers[1]: parts[1],
                        headers[2]: parts[2],
                        headers[3]: parts[3],
                        headers[4]: parts[4],
                        headers[5]: ','.join(parts[5:])  # Combine comment parts
                    }
                else:
                    row = dict(zip(headers, parts))
                df_rows.append(row)
        df = pd.DataFrame(df_rows)
    else:
        df = pd.read_csv(csv_file)
    
    df.to_sql(table_name, conn, if_exists='append', index=False)
    row_count = len(df)
    print(f"Inserted {row_count} rows into {table_name}")

conn.close()
print(f"\nDatabase created successfully: {db_path}")

