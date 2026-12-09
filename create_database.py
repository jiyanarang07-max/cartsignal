
import sqlite3
import pandas as pd

# SECTION 1: Load cleaned dataset

df = pd.read_csv("checkouts_cleaned.csv")

# SECTION 2: Separate checkout and order data

checkouts = df.drop(
    columns=["order_id", "order_status"]
)

orders = df.loc[
    df["status"] == "Success",
    ["order_id", "checkout_id", "order_status"]
].copy()

# SECTION 3: Connect to SQLite

conn = sqlite3.connect("cartsignal.db")

conn.execute("PRAGMA foreign_keys = ON")

# SECTION 4: Create database tables

with conn:

    conn.execute("DROP TABLE IF EXISTS orders")
    conn.execute("DROP TABLE IF EXISTS checkouts")

    conn.execute("""
        CREATE TABLE checkouts (
            checkout_id INTEGER PRIMARY KEY,
            date TEXT NOT NULL,
            timestamp TEXT,
            device TEXT,
            customer_type TEXT,
            payment_method TEXT,
            cart_value REAL NOT NULL,
            status TEXT NOT NULL,
            payment_attempted TEXT,
            cod_confirmation_attempted TEXT,
            failure_reason TEXT,
            order_value_band TEXT,
            timestamp_missing INTEGER,
            is_high_value_outlier INTEGER
        )
    """)

    conn.execute("""
        CREATE TABLE orders (
            order_id TEXT PRIMARY KEY NOT NULL,
            checkout_id INTEGER UNIQUE NOT NULL,
            order_status TEXT NOT NULL,
            FOREIGN KEY (checkout_id)
                REFERENCES checkouts(checkout_id)
        )
    """)

# SECTION 5: Insert data into tables

checkouts.to_sql(
    "checkouts",
    conn,
    if_exists="append",
    index=False
)

orders.to_sql(
    "orders",
    conn,
    if_exists="append",
    index=False
)

# SECTION 6: Verify database records

print("CARTSIGNAL DATABASE")
print("=" * 40)

checkout_count = conn.execute(
    "SELECT COUNT(*) FROM checkouts"
).fetchone()[0]

order_count = conn.execute(
    "SELECT COUNT(*) FROM orders"
).fetchone()[0]

print("Checkout records:", checkout_count)
print("Order records:", order_count)

assert checkout_count == len(checkouts)
assert order_count == len(orders)

violations = conn.execute(
    "PRAGMA foreign_key_check"
).fetchall()

assert not violations, "Foreign key violations detected"

print("Foreign key violations:", len(violations))

# SECTION 7: Preview database tables

print("\nCHECKOUT TABLE PREVIEW")

print(pd.read_sql_query(
    "SELECT checkout_id, device, status FROM checkouts LIMIT 5",
    conn
))

print("\nORDERS TABLE PREVIEW")

print(pd.read_sql_query(
    "SELECT * FROM orders LIMIT 5",
    conn
))

# SECTION 8: Close database connection

conn.close()

print("\nDatabase created successfully!")
