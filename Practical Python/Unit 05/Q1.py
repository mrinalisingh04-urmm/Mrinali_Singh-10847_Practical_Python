
# Q5.1 END-TO-END SALES DATA CLEANING & AGGREGATION

import pandas as pd
import numpy as np

# STEP 1: CREATE SALES DATAFRAME

data = {
    "Order_ID": [
        101, 102, 103, 104, 105,
        106, 107, 108, 109, 110,
        111, 112, 113, 114, 115,
        116, 117
    ],

    "Date": [
        "2026-12-01", "2026-12-02", "2026-12-03",
        "2026-12-04", "2026-12-05", "2026-12-06",
        "2026-12-07", "2026-12-08", "2026-12-09",
        "2026-12-10", "2026-12-11", "2026-12-12",
        "2026-12-13", "2026-12-14", "2026-12-15",
        "2026-12-16", "2026-12-17"
    ],

    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East",
        np.nan, "West"
    ],

    "Category": [
        "Electronics", "Fashion", "Food", "Electronics",
        "Fashion", "Food", "Electronics", "Fashion",
        "Food", "Electronics", "Fashion", "Food",
        "Electronics", "Fashion", "Food", "Electronics",
        np.nan
    ],

    "Product": [
        "Laptop", "Shoes", "Rice", "Mobile", "Shirt",
        "Oil", "Tablet", "Bag", "Wheat", "Laptop",
        "Jeans", "Rice", "Mobile", "Shoes", "Oil",
        "Tablet", "Bag"
    ],

    "Units_Sold": [
        2, 5, 10, np.nan, 4, 8, 3, 6, 12,
        2, 5, np.nan, 4, 7, 9, 3, 6
    ],

    "Unit_Price": [
        40000, 1500, 50, 30000, np.nan,
        120, 20000, 1000, 45, 40000,
        1800, 50, 30000, 1500, 120,
        np.nan, 1000
    ]
}

df = pd.DataFrame(data)

# Add two duplicate rows
df = pd.concat(
    [df, df.iloc[[0, 1]]],
    ignore_index=True
)

print("===== ORIGINAL SALES DATA =====")
print(df)


# STEP 2: CHECK MISSING VALUES AND DUPLICATES

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())


# STEP 3: REMOVE DUPLICATES

df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print(df)


# STEP 4: HANDLE MISSING VALUES

# Numeric columns: Median
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Categorical columns: Mode
df["Region"] = df["Region"].fillna(
    df["Region"].mode()[0]
)

df["Category"] = df["Category"].fillna(
    df["Category"].mode()[0]
)

print("\nAfter Handling Missing Values:")
print(df)


# STEP 5: SERIES ARITHMETIC AND DATA ALIGNMENT

units = df["Units_Sold"]
price = df["Unit_Price"]

# Series multiplication
df["Total_Sales"] = units * price

print("\nTotal Sales Calculated:")
print(df[["Order_ID", "Units_Sold", "Unit_Price", "Total_Sales"]])


# Demonstrating Series Alignment
series1 = pd.Series([100, 200, 300], index=["A", "B", "C"])
series2 = pd.Series([10, 20, 30], index=["A", "B", "D"])

print("\nSeries Alignment:")
print(series1 + series2)


# STEP 6: FILTER USING LOC

print("\nSales Greater Than 5000:")

filtered_data = df.loc[df["Total_Sales"] > 5000]

print(filtered_data)


# STEP 7: INDEXING USING ILOC

print("\nFirst Five Rows:")
print(df.iloc[0:5])

print("\nFirst Three Columns:")
print(df.iloc[:, 0:3])


# STEP 8: GROUPBY REGION

print("\n===== REGION-WISE SALES =====")

region_summary = df.groupby("Region").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
)

print(region_summary)


# STEP 9: GROUPBY CATEGORY

print("\n===== CATEGORY-WISE SALES =====")

category_summary = df.groupby("Category").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
)

print(category_summary)


# STEP 10: DESCRIPTIVE STATISTICS

print("\n===== DESCRIPTIVE STATISTICS =====")

print(df.describe())


# STEP 11: SAVE CLEANED DATA

df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned data saved to cleaned_sales.csv")

print("\nSales Data Analysis Completed Successfully!")
