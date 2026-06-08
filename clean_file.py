import pandas as pd

df = pd.read_csv('data/sales_data.csv')
print("UNCLEANED\n",df.head())
df = df.dropna(subset=["Date", "Product", "Region"])
df["Product"] = df["Product"].replace({
    "lapt0p": "laptop"
})
df["Product"] = df["Product"].astype(str).str.strip().str.lower()
df["Region"] = df["Region"].astype(str).str.strip().str.lower()
df["Units_Sold"] = pd.to_numeric(df["Units_Sold"], errors="coerce")
df["Price_Per_Unit"] = pd.to_numeric(df["Price_Per_Unit"], errors="coerce")
df = df[(df["Units_Sold"] > 0) & (df["Price_Per_Unit"] > 0)]
df = df.drop_duplicates()
df["Revenue"] = df["Units_Sold"] * df["Price_Per_Unit"]
df = df.reset_index(drop=True)

print("CLEANED\n",df.head())

df.to_csv("reports/clean_sales_data.csv", index=False)



