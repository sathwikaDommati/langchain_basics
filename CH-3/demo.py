import sqlite3

# Connect database
conn = sqlite3.connect("SalesDB/sales1.db")

# Create cursor
cursor = conn.cursor()

# Execute query
cursor.execute("SELECT * FROM customer")

# Fetch records
rows = cursor.fetchall()

# Print records
for row in rows:
    print(row)

# Close connection
conn.close()