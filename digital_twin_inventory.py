import pandas as pd
import matplotlib.pyplot as plt

# Load datasets
inventory = pd.read_csv("inventory_data.csv")
sales = pd.read_csv("sales_data.csv")

# -----------------------------
# Calculate total sales
# -----------------------------
total_sales = sales.drop(columns=["Day"]).sum()

sales_summary = pd.DataFrame({
    "Product": total_sales.index,
    "Total Sales": total_sales.values
})

# Top 10 products
top_products = sales_summary.sort_values(by="Total Sales", ascending=False).head(10)

# -----------------------------
# GRAPH 1: Top Selling Products
# -----------------------------
plt.figure(figsize=(10,6))

plt.bar(top_products["Product"], top_products["Total Sales"])

plt.title("Top Selling Products (30 Days)")
plt.xlabel("Product")
plt.ylabel("Units Sold")

plt.xticks(rotation=45)

plt.show()

input("Press ENTER for next graph...")

# -----------------------------
# GRAPH 2: Sales Distribution
# -----------------------------
plt.figure(figsize=(8,8))

plt.pie(
    top_products["Total Sales"],
    labels=top_products["Product"],
    autopct="%1.1f%%"
)

plt.title("Sales Distribution (Top 10 Products)")

plt.show()

input("Press ENTER for next graph...")

# -----------------------------
# GRAPH 3: Daily Sales Trend
# -----------------------------
daily_sales = sales.drop(columns=["Day"]).sum(axis=1)

plt.figure(figsize=(10,6))

plt.plot(sales["Day"], daily_sales, marker="o")

plt.title("Daily Sales Trend")
plt.xlabel("Day")
plt.ylabel("Units Sold")

plt.show()

input("Press ENTER for next graph...")

# -----------------------------
# GRAPH 4: Inventory vs Sales
# -----------------------------
comparison = pd.merge(
    inventory[["Product","Initial Inventory"]],
    sales_summary,
    on="Product"
)

plt.figure(figsize=(12,6))

plt.bar(comparison["Product"], comparison["Initial Inventory"], label="Inventory")
plt.bar(comparison["Product"], comparison["Total Sales"], alpha=0.7, label="Sales")

plt.title("Inventory vs Sales Comparison")

plt.xticks(rotation=90)

plt.legend()

plt.show()

# -----------------------------
# FEATURE 1: LOW STOCK ALERT
# -----------------------------

print("\n⚠ LOW STOCK ALERT SYSTEM\n")

for index, row in comparison.iterrows():
    
    remaining = row["Initial Inventory"] - row["Total Sales"]
    
    if remaining < 20:
        print(f"ALERT: {row['Product']} stock is LOW (Remaining: {remaining})")

# -----------------------------
# FEATURE 2: DEMAND PREDICTION
# -----------------------------

avg_daily_sales = daily_sales.mean()

predicted_sales = []

for i in range(1,8):
    predicted_sales.append(avg_daily_sales)

future_days = range(31,38)

plt.figure(figsize=(10,6))

plt.plot(sales["Day"], daily_sales, label="Actual Sales")
plt.plot(future_days, predicted_sales, linestyle="dashed", marker="o", label="Predicted Sales")

plt.title("7-Day Demand Prediction")

plt.xlabel("Day")
plt.ylabel("Units Sold")

plt.legend()

plt.show()
