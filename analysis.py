import pandas as pd
df = pd.read_csv('reports/clean_sales_data.csv')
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
analysis()