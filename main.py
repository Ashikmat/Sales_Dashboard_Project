import pandas as pd
import numpy as np


np.random.seed(42)


data = {
    "Date": pd.date_range(start="2025-01-01", periods=100),
    "Product": np.random.choice(["Laptop", "Phone", "Tablet", "Headphones"], 100),
    "Region": np.random.choice(["Kuwait", "UAE", "Qatar", "Saudi"], 100),
    "Units_Sold": np.random.randint(1, 20, 100),
    "Price_Per_Unit": np.random.randint(50, 1500, 100)
}

df = pd.DataFrame(data)


df["Revenue"] = df["Units_Sold"] * df["Price_Per_Unit"]

#print("HEAD",df.head())


#print("INFO",df.info())
#print("DESCRIBE",df.describe())


print(df.isnull().sum())

#print("Duplicates:", df.duplicated().sum())


df = df.drop_duplicates()


df = df.dropna()

def analysis():
    total_revenue = df["Revenue"].sum()
    print("Total Revenue:", total_revenue)
    best_product = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False)
    print("Best 4 Products:\n",best_product)
    best_region = df.groupby("Region")["Revenue"].sum().sort_values(ascending=False)
    print("Best 4 Regions:\n",best_region)
    daily_sales = df.groupby("Date")["Revenue"].sum()
    print("Best 5 Dates:\n",daily_sales.head())
    avg_order_value = df["Revenue"].mean()
    print("Average Order Value:", avg_order_value)

import matplotlib.pyplot as plt

def chart():
    product_sales = df.groupby("Product")["Revenue"].sum()

    product_sales.plot(kind="bar")
    plt.title("Revenue by Product")
    plt.xlabel("Product")
    plt.ylabel("Revenue")
    plt.show()

    region_sales = df.groupby("Region")["Revenue"].sum()

    region_sales.plot(kind="bar")
    plt.title("Revenue by Region")
    plt.xlabel("Region")
    plt.ylabel("Revenue")
    plt.show()

    daily_sales = df.groupby("Date")["Revenue"].sum()

    daily_sales.plot(kind="line")
    plt.title("Daily Sales Trend")
    plt.xlabel("Date")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.show()

analysis()
chart()
