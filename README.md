# Synthetic E-Commerce SQL Database

A synthetic e-commerce dataset with SQLite database setup and sample queries. This project includes CSV data files, a Python ingestion script, and SQL queries for analyzing e-commerce transactions.

## Project Structure

```
synthetic-ecommerce-sql-ai/
├── data/
│   ├── products.csv       # Product catalog (40 products)
│   ├── customers.csv      # Customer information (40 customers)
│   ├── orders.csv         # Order records (50 orders)
│   ├── order_items.csv    # Order line items (100 items)
│   ├── reviews.csv        # Product reviews (50 reviews)
│   └── ecom.db            # SQLite database (generated)
├── ingest/
│   └── csv_to_sqlite.py   # Script to load CSV data into SQLite
├── queries/
│   └── order_summary_query.sql  # Sample SQL query for order summaries
└── README.md
```

## Database Schema

### Products
- `product_id` (INTEGER PRIMARY KEY)
- `sku` (TEXT)
- `name` (TEXT)
- `category` (TEXT)
- `price` (REAL)
- `stock_qty` (INTEGER)

### Customers
- `customer_id` (INTEGER PRIMARY KEY)
- `first_name` (TEXT)
- `last_name` (TEXT)
- `email` (TEXT)
- `signup_date` (TEXT, YYYY-MM-DD)
- `country` (TEXT)

### Orders
- `order_id` (INTEGER PRIMARY KEY)
- `customer_id` (INTEGER, FOREIGN KEY → customers)
- `order_date` (TEXT, YYYY-MM-DD)
- `status` (TEXT: placed/paid/shipped/delivered/cancelled)
- `total_amount` (REAL)

### Order Items
- `item_id` (INTEGER PRIMARY KEY)
- `order_id` (INTEGER, FOREIGN KEY → orders)
- `product_id` (INTEGER, FOREIGN KEY → products)
- `quantity` (INTEGER)
- `unit_price` (REAL)

### Reviews
- `review_id` (INTEGER PRIMARY KEY)
- `customer_id` (INTEGER, FOREIGN KEY → customers)
- `product_id` (INTEGER, FOREIGN KEY → products)
- `rating` (INTEGER, 1-5)
- `review_date` (TEXT, YYYY-MM-DD)
- `comment` (TEXT)

## Prerequisites

- Python 3.6+
- pandas
- sqlite3 (included with Python)

Install pandas if needed:
```bash
pip install pandas
```

## Setup

1. Clone or download this repository

2. Run the ingestion script to create the SQLite database:
```bash
python ingest/csv_to_sqlite.py
```

This will:
- Create `data/ecom.db` SQLite database
- Create all tables with proper schemas and foreign keys
- Load data from CSV files into the database
- Print confirmation of rows inserted per table

Expected output:
```
Inserted 40 rows into products
Inserted 40 rows into customers
Inserted 50 rows into orders
Inserted 100 rows into order_items
Inserted 50 rows into reviews

Database created successfully: data/ecom.db
```

## Usage

### Querying the Database

You can query the database using SQLite command-line tool or any SQLite client:

```bash
sqlite3 data/ecom.db
```

Example queries:

```sql
-- View all products
SELECT * FROM products LIMIT 10;

-- Count orders by status
SELECT status, COUNT(*) as count 
FROM orders 
GROUP BY status;

-- Find top customers by order value
SELECT 
    c.first_name || ' ' || c.last_name AS customer_name,
    SUM(o.total_amount) AS total_spent
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id
ORDER BY total_spent DESC
LIMIT 10;
```

### Sample Query: Order Summary Report

Run the included order summary query:

```bash
sqlite3 data/ecom.db < queries/order_summary_query.sql
```

This query returns:
- Order details (ID, date, customer info)
- Total amount
- Item count and distinct products
- Top product by quantity
- Average product rating

## Data Characteristics

- **Products**: 40 products across Electronics, Accessories, Home, Furniture, Wearables, and Outdoors categories
- **Customers**: 40 customers from various countries
- **Orders**: 50 orders with statuses: placed, paid, shipped, delivered, cancelled
- **Order Items**: 100 line items linking orders to products
- **Reviews**: 50 product reviews with ratings 1-5

All data maintains referential integrity with proper foreign key relationships.

## Notes

- The ingestion script handles special cases like unquoted commas in CSV comment fields
- Foreign keys are enabled in SQLite (`PRAGMA foreign_keys = ON`)
- Dates are stored as TEXT in YYYY-MM-DD format
- The database file (`ecom.db`) is regenerated each time you run the ingestion script

## License

This is a synthetic dataset for educational and testing purposes.

