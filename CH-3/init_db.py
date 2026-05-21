import sqlite3

conn = sqlite3.connect("SalesDB/sales1.db")

cur = conn.cursor()

cur.execute("""
CREATE TABLE customer (

    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT NOT NULL,
    product_name TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL,
    total REAL NOT NULL

)
""")

cur.execute("""
INSERT INTO customer
(customer_name, product_name, quantity, price, total)

VALUES
('John Doe', 'Product A', 10, 100.0, 1000.0),
('Jane Smith', 'Product B', 20, 200.0, 4000.0),
('Bob Johnson', 'Product C', 30, 300.0, 9000.0)
""")

conn.commit()

conn.close()

print("Database initialized successfully")

