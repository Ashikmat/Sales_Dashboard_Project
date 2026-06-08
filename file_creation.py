import pandas as pd
import numpy as np

np.random.seed(42)

data = {
    "Date": pd.date_range(start="2025-01-01", periods=100),

    "Product": np.random.choice(
        ["Laptop", "Phone", "Tablet", "Headphones", None, "lapt0p", "PHONE "],
        100
    ),

    "Region": np.random.choice(
        ["Kuwait", "UAE", "Qatar", "Saudi", "", None, "kuwait "],
        100
    ),

    "Units_Sold": np.random.choice(
        [1, 2, 5, 10, -3, None, "five", 999],
        100
    ),

    "Price_Per_Unit": np.random.choice(
        [50, 100, 500, 1500, None, -200, "1000", 0],
        100
    )
}

df = pd.DataFrame(data)

# introduce missing dates + duplicates
df.loc[np.random.choice(df.index, 10), "Date"] = None
df = pd.concat([df, df.sample(5)], ignore_index=True)

# wrong revenue (mixed types + errors)
df["Revenue"] = df["Units_Sold"] * df["Price_Per_Unit"]

# save dataframe to Excel file
df.to_csv("data/sales_data.csv", index=False)