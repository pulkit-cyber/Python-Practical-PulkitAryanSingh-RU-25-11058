# Name        : Pulkit Aryan Singh
# Roll Number : RU-25-11058
# Unit        : 5
# Question    : 5.1 - End-to-End Sales Data Cleaning & Aggregation

import numpy as np
import pandas as pd

pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 20)

columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
rows = [
    (1001, "2026-01-05", "North", "Electronics", "Laptop", 2, 55000),
    (1002, "2026-01-09", "South", "Furniture", "Chair", 10, 2500),
    (1003, "2026-01-14", "East", "Electronics", "Mouse", 25, 600),
    (1004, "2026-01-21", "West", "Stationery", "Notebook", 100, 60),
    (1005, "2026-02-02", "North", "Furniture", "Desk", np.nan, 7000),
    (1006, "2026-02-08", "South", "Electronics", "Monitor", 5, 12000),
    (1007, "2026-02-15", np.nan, "Electronics", "Keyboard", 15, 1200),
    (1008, "2026-02-23", "East", "Stationery", "Pen Pack", 80, 150),
    (1009, "2026-03-03", "North", "Electronics", "Headphones", 12, np.nan),
    (1010, "2026-03-11", "West", "Furniture", "Bookshelf", 4, 5500),
    (1011, "2026-03-17", "North", np.nan, "Webcam", 8, 2200),
    (1012, "2026-03-25", "South", "Stationery", "Marker Set", 60, 220),
    (1013, "2026-04-04", "West", "Electronics", "Printer", 3, 14000),
    (1014, "2026-04-12", "North", "Furniture", "Chair", 14, 2500),
    (1015, "2026-04-20", "East", "Stationery", "Notebook", np.nan, 60),
    (1016, "2026-04-28", "South", "Electronics", "Mouse", 30, 600),
]

df = pd.DataFrame(rows, columns=columns)
df = pd.concat([df, df.iloc[[1, 6]]], ignore_index=True)     # add 2 duplicate rows

print("===== RAW DATA =====")
print(df.to_string())
print("\nMissing values per column:")
print(df.isna().sum())
print("\nDuplicate rows:", df.duplicated().sum())

# ---------- Cleaning ----------
df = df.drop_duplicates().reset_index(drop=True)

for column in ["Units_Sold", "Unit_Price"]:          # numbers: fill with median
    df[column] = df[column].fillna(df[column].median())
for column in ["Region", "Category"]:                # text: fill with mode
    df[column] = df[column].fillna(df[column].mode()[0])

df["Units_Sold"] = df["Units_Sold"].round().astype(int)
df["Date"] = pd.to_datetime(df["Date"])

# ---------- Series arithmetic and data alignment ----------
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

# This Series has only a few index labels, in a different order.
# Pandas matches values by index label, not by position.
discount = pd.Series({5: 3000, 0: 5000, 9: 1000})
df["Net_Sales"] = df["Total_Sales"].sub(discount, fill_value=0)

print("\n===== CLEANED DATA =====")
print(df.to_string())

# ---------- Filtering ----------
print("\n===== loc: orders with Total_Sales above 30,000 =====")
print(df.loc[df["Total_Sales"] > 30000, ["Order_ID", "Region", "Product", "Total_Sales"]])

print("\n===== iloc: first 5 rows, first 5 columns =====")
print(df.iloc[:5, :5])

# ---------- Grouped summaries ----------
print("\n===== SUMMARY BY REGION =====")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))

print("\n===== SUMMARY BY CATEGORY =====")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))

print("\n===== describe() =====")
print(df[["Units_Sold", "Unit_Price", "Total_Sales", "Net_Sales"]].describe().round(2))
