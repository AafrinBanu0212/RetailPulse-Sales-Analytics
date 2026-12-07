
import sqlite3
import pandas as pd

# Connect to SQLite Database
conn = sqlite3.connect("database/retailpulse.db")

# Load cleaned dataset
df = pd.read_csv("data/cleaned_sales_data.csv")

# Store data in SQLite
df.to_sql(
    "sales",
    conn,
    if_exists="replace",
    index=False
)

print("Database created successfully!")

# Verify records
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM sales")

total_records = cursor.fetchone()[0]

print("Total Records Stored:", total_records)

# SQL Query 1: Total Revenue
cursor.execute("""
SELECT SUM(Revenue)
FROM sales
""")

print("Total Revenue:", cursor.fetchone()[0])

# SQL Query 2: Category Performance
print("\nCategory-wise Revenue:")

cursor.execute("""
SELECT Category, SUM(Revenue)
FROM sales
GROUP BY Category
ORDER BY SUM(Revenue) DESC
""")

for row in cursor.fetchall():
    print(row)

# SQL Query 3: Region Performance
print("\nRegion-wise Profit:")

cursor.execute("""
SELECT Region, SUM(Profit)
FROM sales
GROUP BY Region
ORDER BY SUM(Profit) DESC
""")

for row in cursor.fetchall():
    print(row)

conn.close()

print("\nSQL Analysis Completed!")
