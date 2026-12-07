
import pandas as pd
import sqlite3

# Read cleaned CSV
csv_df = pd.read_csv("data/cleaned_sales_data.csv")

# Read SQLite database
conn = sqlite3.connect("database/retailpulse.db")
sql_df = pd.read_sql_query("SELECT * FROM sales", conn)
conn.close()

print("\n===== RETAILPULSE QUALITY CHECK =====")

# Check 1: Record count
print("\n1. Record Count")
print("CSV:", len(csv_df))
print("SQL:", len(sql_df))
print("PASS" if len(csv_df) == len(sql_df) else "FAIL")

# Check 2: Revenue
csv_revenue = csv_df["Revenue"].sum()
sql_revenue = sql_df["Revenue"].sum()

print("\n2. Revenue Validation")
print("CSV Revenue:", csv_revenue)
print("SQL Revenue:", sql_revenue)
print("PASS" if csv_revenue == sql_revenue else "FAIL")

# Check 3: Profit
csv_profit = csv_df["Profit"].sum()
sql_profit = sql_df["Profit"].sum()

print("\n3. Profit Validation")
print("CSV Profit:", csv_profit)
print("SQL Profit:", sql_profit)
print("PASS" if csv_profit == sql_profit else "FAIL")

# Check 4: Missing Values
print("\n4. Missing Values")
print(csv_df.isnull().sum())

# Check 5: Duplicate Orders
print("\n5. Duplicate Order IDs")
print(csv_df["Order_ID"].duplicated().sum())

# Check 6: Negative Values
print("\n6. Invalid Quantity")
print((csv_df["Quantity"] <= 0).sum())

print("\n===== QUALITY CHECK COMPLETED =====")
