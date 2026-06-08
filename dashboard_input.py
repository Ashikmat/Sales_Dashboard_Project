import pandas as pd

df = pd.read_csv('reports/clean_sales_data.csv')


def analysis():
    total_revenue = df["Revenue"].sum()

    best_product = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False)
    best_region = df.groupby("Region")["Revenue"].sum().sort_values(ascending=False)
    daily_sales = df.groupby("Date")["Revenue"].sum()
    avg_order_value = df["Revenue"].mean()

    return total_revenue, avg_order_value, best_product, best_region, daily_sales


def chart():
    product_sales = df.groupby("Product")["Revenue"].sum()
    region_sales = df.groupby("Region")["Revenue"].sum()
    daily_sales = df.groupby("Date")["Revenue"].sum()

    return product_sales, region_sales, daily_sales


