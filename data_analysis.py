import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales_data.csv")
print("CSV Loaded Successfully")

print(df.shape)
print(df.info())
print(df.describe())
print(df.head())

print(df.isna().sum())

high_sales = df[df["Sales"] > 500]
print(high_sales.head())

category_sales = df.groupby("Category")["Sales"].sum()
print(category_sales)

region_sales = df.groupby("Region")["Sales"].sum()
print(region_sales)

daily_sales = df.groupby("Date")["Sales"].sum()
print(daily_sales.head())

plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar")
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))
region_sales.plot(kind="bar")
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 5))
daily_sales.plot(kind="line")
plt.title("Daily Sales Trend")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()

best_product = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)
print(best_product.head())

category_sales.to_csv("category_sales_output.csv")
region_sales.to_csv("region_sales_output.csv")

print("Analysis Completed Successfully.")