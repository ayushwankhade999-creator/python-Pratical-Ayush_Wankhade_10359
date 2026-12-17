# Name: Ayush Wankhade
# Roll Number: RU-25-10359
# Unit: 5
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import numpy as np
import pandas as pd

cols = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
rows = [
    (1001, "2026-01-05", "North", "Electronics", "Headphones", 10, 1500),
    (1002, "2026-01-07", "South", "Furniture", "Chair", 4, 3200),
    (1003, "2026-01-09", "East", "Electronics", "Mouse", 25, 600),
    (1004, "2026-01-12", "West", "Stationery", "Notebook", 100, 45),
    (1005, "2026-01-15", "North", "Furniture", "Desk", np.nan, 7500),
    (1006, "2026-01-18", "South", "Electronics", "Keyboard", 15, np.nan),
    (1007, "2026-01-20", None, "Stationery", "Pen Box", 60, 120),
    (1008, "2026-01-22", "East", "Furniture", "Shelf", 6, 4100),
    (1009, "2026-01-25", "West", "Electronics", "Webcam", 12, 2200),
    (1010, "2026-01-28", "North", "Stationery", "Stapler", 40, 90),
    (1011, "2026-02-01", "South", None, "Lamp", 9, 1300),
    (1012, "2026-02-04", "East", "Electronics", "Speaker", 8, 3500),
    (1013, "2026-02-06", "West", "Furniture", "Sofa", 2, 18000),
    (1014, "2026-02-09", "North", "Electronics", "Monitor", 7, 9500),
    (1015, "2026-02-12", "South", "Stationery", "Marker", 80, 30),
    (1003, "2026-01-09", "East", "Electronics", "Mouse", 25, 600),     # duplicate
    (1012, "2026-02-04", "East", "Electronics", "Speaker", 8, 3500),   # duplicate
]
df = pd.DataFrame(rows, columns=cols)
print("RAW DATA:", df.shape, "\nMissing values:\n", df.isna().sum(), "\n")

# --- Cleaning ---
df = df.drop_duplicates().reset_index(drop=True)
print("After removing duplicates:", df.shape)
for col in ["Units_Sold", "Unit_Price"]:
    df[col] = df[col].fillna(df[col].median())            # numeric -> median
for col in ["Region", "Category"]:
    df[col] = df[col].fillna(df[col].mode()[0])           # categorical -> mode
df["Units_Sold"] = df["Units_Sold"].astype(int)
df["Date"] = pd.to_datetime(df["Date"])

# --- Series arithmetic & data alignment ---
df = df.set_index("Order_ID")
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
bonus = pd.Series({1001: 500, 1002: 300, 9999: 100})       # partially-matching index
print("\nAlignment demo (Total_Sales + bonus):\n", (df["Total_Sales"] + bonus).head(4))
print("\nCLEAN DATA:\n", df.head())

# --- loc / iloc filtering ---
print("\nloc  -> North region sales:\n", df.loc[df["Region"] == "North", ["Product", "Total_Sales"]])
print("\nloc  -> Total_Sales > 50000:\n", df.loc[df["Total_Sales"] > 50000, ["Product", "Total_Sales"]])
print("\niloc -> first 3 rows, first 4 cols:\n", df.iloc[:3, :4])

# --- groupby summaries ---
for key in ("Region", "Category"):
    print(f"\nGrouped by {key}:\n", df.groupby(key)["Total_Sales"].agg(["sum", "mean", "count"]).round(2))

print("\nDescribe:\n", df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))
df.to_csv("clean_sales.csv")
