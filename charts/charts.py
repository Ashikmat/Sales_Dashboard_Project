import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('reports/clean_sales_data.csv')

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


chart()
