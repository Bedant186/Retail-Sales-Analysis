import pandas as pd

data = {
    "Order_ID": [101, 102, 103, 104, 105, 106],
    "Product": ["Laptop", "Mobile", "Tablet", "Laptop", "Mobile", "Tablet"],
    "City": ["Delhi", "Mumbai", "Delhi", "Mumbai", "Delhi", "Mumbai"],
    "Quantity": [2, 3, 4, 1, 5, 2],
    "Price": [40000, 15000, 10000, 40000, 15000, 10000],
    "Order_Date": [
    "2026-01-05",
    "2026-01-12",
    "2026-02-03",
    "2026-02-15",
    "2026-03-08",
    "2026-03-20"
]
}

df = pd.DataFrame(data)

print(df)

df["Revenue"] = df["Quantity"] * df["Price"]

print(df)

total_revenue = df["Revenue"].sum()
print(total_revenue)

product_revenue = df.groupby("Product")["Revenue"].sum()
print(product_revenue)

revenue_city = df.groupby("City")["Revenue"].sum()
print(revenue_city)

print(product_revenue.sort_values(ascending=False).head(1))

revenue_share = (product_revenue * 100) / total_revenue
print(revenue_share)

df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Month"] = df["Order_Date"].dt.month

monthly_revenue = df.groupby("Month")["Revenue"].sum()
monthly_revenue.sort_values(ascending=False)
print(monthly_revenue)

aov = total_revenue / len(df)
print(aov)

orders_city = df.groupby("City")["Order_ID"].count()
aov_city = revenue_city / orders_city
print(aov_city)

print("City Revenue:")
print(revenue_city)

print("\nOrders per City:")
print(orders_city)

print("\nCity AOV:")
print(revenue_city / orders_city)

cost_mappings = {
    "Laptop" : 30000,
    "Mobile": 10000,
    "Tablet": 6000
}

df["Cost"] = df["Product"].map(cost_mappings)

df["Profit"] = (df["Price"] - df["Cost"]) * df["Quantity"]
print(df)

total_profit = df["Profit"].sum()
print(total_profit)

profit_margin = total_profit * 100 / total_revenue
print(profit_margin)

product_profit = df.groupby("Product")["Profit"].sum()
print(product_profit)

profit_margin_product = (product_profit * 100) / product_revenue
print(profit_margin_product)

print(profit_margin_product.sort_values(ascending=False))

df.to_csv("retail_sales_analysis.csv", index=False)
print("Dataset exported successfully!")