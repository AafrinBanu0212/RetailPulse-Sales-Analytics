
import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

products = {
    "Laptop": ("Electronics", 45000, 35000),
    "Mobile": ("Electronics", 20000, 15000),
    "Shirt": ("Fashion", 1000, 500),
    "Shoes": ("Fashion", 2500, 1400),
    "Chair": ("Furniture", 4000, 2500),
    "Table": ("Furniture", 7000, 4500),
    "Rice": ("Grocery", 1200, 900),
    "Oil": ("Grocery", 800, 600)
}

regions = ["North", "South", "East", "West"]

data = []

start_date = datetime(2026, 1, 1)

for i in range(1, 501):

    product = random.choice(list(products.keys()))
    category, price, cost = products[product]

    quantity = random.randint(1, 5)
    order_date = start_date + timedelta(
        days=random.randint(0, 364)
    )

    data.append({
        "Order_ID": i,
        "Order_Date": order_date.strftime("%Y-%m-%d"),
        "Product": product,
        "Category": category,
        "Region": random.choice(regions),
        "Quantity": quantity,
        "Price": price,
        "Cost_Price": cost
    })

df = pd.DataFrame(data)

df.to_csv("data/sales_data.csv", index=False)

print("Dataset created successfully!")
print("Total Records:", len(df))
print(df.head())
