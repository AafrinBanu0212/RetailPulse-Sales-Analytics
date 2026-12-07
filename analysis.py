
import pandas as pd

# Load Dataset
df = pd.read_csv("data/sales_data.csv")

print("\n===== DATASET INFORMATION =====")
print("Original Records:", len(df))
print("Missing Values:\n", df.isnull().sum())
print("Duplicate Records:", df.duplicated().sum())

# Data Cleaning
df = df.drop_duplicates()
df = df.dropna()

# Convert date column
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Calculate Revenue
df["Revenue"] = df["Quantity"] * df["Price"]

# Calculate Profit
df["Profit"] = (
    df["Quantity"] * (df["Price"] - df["Cost_Price"])
)

# Calculate Profit Margin
total_revenue = df["Revenue"].sum()
total_profit = df["Profit"].sum()

profit_margin = (
    total_profit / total_revenue * 100
    if total_revenue > 0 else 0
)

print("\n===== BUSINESS OVERVIEW =====")
print("Total Orders:", df["Order_ID"].nunique())
print("Total Revenue:", total_revenue)
print("Total Profit:", total_profit)
print("Profit Margin:", round(profit_margin, 2), "%")

# Category-wise Analysis
print("\n===== CATEGORY PERFORMANCE =====")

category_sales = df.groupby("Category")["Revenue"].sum()

print(category_sales.sort_values(ascending=False))

# Region-wise Analysis
print("\n===== REGION PERFORMANCE =====")

region_profit = df.groupby("Region")["Profit"].sum()

print(region_profit.sort_values(ascending=False))

# Top 5 Products
print("\n===== TOP 5 PRODUCTS =====")

top_products = (
    df.groupby("Product")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print(top_products)

# Monthly Sales Analysis
print("\n===== MONTHLY SALES =====")

df["Month"] = df["Order_Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Revenue"].sum()

print(monthly_sales)

# Save Cleaned Data
df.to_csv("data/cleaned_sales_data.csv", index=False)

print("\nAnalysis Completed Successfully!")
print("Cleaned Dataset Saved!")
