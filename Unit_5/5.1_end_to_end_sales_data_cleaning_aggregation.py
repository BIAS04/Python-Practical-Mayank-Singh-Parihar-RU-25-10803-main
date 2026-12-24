# Name: [Your Name] | Roll No: [Your Roll No]
# Unit: 5 | Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
import numpy as np

data = [
    [1001, "2026-01-02", "North", "Electronics", "Mouse", 2, 500],
    [1002, "2026-01-03", "South", "Stationery", "Notebook", 5, 60],
    [1003, "2026-01-04", "East", "Electronics", "Keyboard", 1, 1200],
    [1004, "2026-01-05", "West", "Furniture", "Chair", 2, 2500],
    [1005, "2026-01-06", "North", "Stationery", "Pen", 10, 20],
    [1006, "2026-01-07", "South", "Electronics", "Monitor", 1, 9000],
    [1007, "2026-01-08", "East", "Furniture", "Desk", 1, 5000],
    [1008, "2026-01-09", "West", "Stationery", "File", 4, 40],
    [1009, "2026-01-10", "North", "Electronics", "USB", 3, 400],
    [1010, "2026-01-11", "South", "Furniture", "Shelf", 1, 1800],
    [1011, "2026-01-12", "East", "Stationery", "Marker", 6, 35],
    [1012, "2026-01-13", "West", "Electronics", "Webcam", 2, 1500],
    [1013, "2026-01-14", "North", "Furniture", "Table", 1, 4000],
    [1014, "2026-01-15", "South", "Stationery", "Eraser", 8, 10],
    [1015, "2026-01-16", "East", "Electronics", "Speaker", 2, 1100],
    [1016, "2026-01-17", "West", "Furniture", "Cabinet", 1, 3500],
    [1017, "2026-01-18", "North", "Electronics", "Mouse", 2, 500],  # duplicate row below
    [1018, "2026-01-19", "South", "Stationery", "Notebook", np.nan, 60],
    [1019, "2026-01-20", "East", "Electronics", "Keyboard", 2, np.nan],
    [1020, "2026-01-21", "West", "Furniture", "Chair", 1, 2500]
]

columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)

# Add two duplicate rows and intentional missing values are already present.
df = pd.concat([df, df.iloc[[0, 3]]], ignore_index=True)
print("===== ORIGINAL DATA =====")
print(df)

# Remove duplicate rows.
df = df.drop_duplicates().copy()

# Impute missing numeric values with median and categorical values with mode.
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
for column in ["Region", "Category", "Product"]:
    df[column] = df[column].fillna(df[column].mode()[0])

# Series arithmetic: align both Series by their index.
units = df["Units_Sold"]
prices = df["Unit_Price"]
df["Total_Sales"] = units * prices

print("\n===== CLEANED DATA =====")
print(df)
print("\nUsing loc (North region):")
print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])
print("\nUsing iloc (first five rows):")
print(df.iloc[:5])

print("\n===== GROUPED BY REGION =====")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\n===== GROUPED BY CATEGORY =====")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\n===== DESCRIPTIVE STATISTICS =====")
print(df.describe(include="all"))

df.to_csv("cleaned_sales.csv", index=False)
print("\nCleaned data saved to cleaned_sales.csv")
