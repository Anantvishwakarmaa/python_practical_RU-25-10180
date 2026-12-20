# Name: Anant Vishwakarma
# ERP: RU-25-10180
# Unit: 5
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import numpy as np
import pandas as pd

pd.set_option("display.width", 140)
pd.set_option("display.max_columns", 20)

raw = pd.DataFrame({
    "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115],
    "Date": pd.date_range("2026-11-01", periods=15, freq="3D"),
    "Region": ["North", "South", "East", "West", "North", np.nan, "East", "West", "South", "North",
               "East", "South", "West", "North", "East"],
    "Category": ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery", "Electronics",
                 "Clothing", np.nan, "Grocery", "Clothing", "Electronics", "Grocery", "Electronics", "Clothing"],
    "Product": ["Laptop", "Jacket", "Rice", "Phone", "Shirt", "Wheat", "Tablet", "Jeans", "Oil", "Sugar",
                "Saree", "Camera", "Pulses", "Monitor", "Kurta"],
    "Units_Sold": [5, 12, 40, 8, np.nan, 55, 6, 15, 30, 45, 10, 4, np.nan, 7, 18],
    "Unit_Price": [55000, 2500, 60, 30000, 1200, np.nan, 22000, 1800, 150, 45, 3500, 40000, 110, np.nan, 900],
})
raw = pd.concat([raw, raw.iloc[[2, 7]]], ignore_index=True)

print("RAW DATA (", len(raw), "rows )\n", raw, "\n")
print("Missing values per column:\n", raw.isna().sum(), "\n")
print("Duplicate rows:", raw.duplicated().sum())

df = raw.drop_duplicates().reset_index(drop=True)
for col in ["Units_Sold", "Unit_Price"]:
    df[col] = df[col].fillna(df[col].median())
for col in ["Region", "Category"]:
    df[col] = df[col].fillna(df[col].mode()[0])

print("\nAfter cleaning:", df.shape, "| Missing left:", int(df.isna().sum().sum()))

df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nHigh-value orders (loc, Total_Sales > 100000):")
print(df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Product", "Region", "Total_Sales"]])
print("\nFirst 3 rows, first 4 columns (iloc):\n", df.iloc[:3, :4])
print("\nNorth region Electronics (loc):\n", df.loc[(df["Region"] == "North") & (df["Category"] == "Electronics")])

print("\nSales by Region:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\nSales by Category:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\nUnits by Region & Category:\n",
      df.groupby(["Region", "Category"]).agg(Units=("Units_Sold", "sum"), Orders=("Order_ID", "count")))

print("\nDescribe():\n", df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned data to cleaned_sales.csv")