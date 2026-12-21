# Name: Ranjan Kumar
# Roll Number: 111125
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import numpy as np
import pandas as pd

pd.set_option("display.width", 150)
pd.set_option("display.max_columns", 20)

data = {
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015, 1016, 1003, 1008],
    "Date": ["2026-01-05", "2026-01-12", "2026-01-18", "2026-02-02", "2026-02-09", "2026-02-15", "2026-02-21", "2026-03-03",
             "2026-03-10", "2026-03-17", "2026-03-24", "2026-04-01", "2026-04-08", "2026-04-15", "2026-04-22", "2026-04-29",
             "2026-01-18", "2026-03-03"],
    "Region": ["North", "South", "East", "West", "North", np.nan, "East", "West", "South", "North", "East", "West", "South", "North", "East", "West", "East", "West"],
    "Category": ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery", "Electronics", np.nan, "Clothing", "Grocery", "Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery", "Grocery", np.nan],
    "Product": ["Laptop", "Jacket", "Rice", "Phone", "Shirt", "Wheat", "Tablet", "Jeans", "Saree", "Pulses", "Monitor", "Kurta", "Oil", "Keyboard", "Shoes", "Sugar", "Rice", "Jeans"],
    "Units_Sold": [5, 12, 40, 8, 25, np.nan, 6, 15, 10, 35, 4, 18, 30, 22, 14, np.nan, 40, 15],
    "Unit_Price": [55000, 2500, 60, 30000, 800, 45, 22000, 1800, 3500, np.nan, 12000, 1200, 150, 700, 2200, 48, 60, 1800],
}

df = pd.DataFrame(data)
df["Date"] = pd.to_datetime(df["Date"])

print("=== RAW DATA (with NaN and duplicates) ===")
print(df, "\n")
print("Missing values per column:\n", df.isna().sum(), "\n")
print("Duplicate rows:", df.duplicated().sum())

# 1. Remove duplicates
df = df.drop_duplicates().reset_index(drop=True)

# 2. Impute: numeric -> median, categorical -> mode
for col in ["Units_Sold", "Unit_Price"]:
    df[col] = df[col].fillna(df[col].median())
for col in ["Region", "Category"]:
    df[col] = df[col].fillna(df[col].mode()[0])

# 3. Total_Sales via Series arithmetic (aligned on index)
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\n=== CLEANED DATA ===")
print(df, "\n")

# 4. loc / iloc filtering
print("High-value orders (loc, Total_Sales > 100000):")
print(df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Region", "Product", "Total_Sales"]], "\n")
print("First 3 rows, first 4 columns (iloc):")
print(df.iloc[:3, :4], "\n")

# 5. Grouped summaries
print("Summary by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2), "\n")
print("Summary by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2), "\n")

print("describe():")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

df.to_csv("sales_cleaned.csv", index=False)
print("\nSaved cleaned data to sales_cleaned.csv")
