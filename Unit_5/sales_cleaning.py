import numpy as np
import pandas as pd

data = {
    "Order_ID":   [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015, 1003, 1010],
    "Date":       pd.date_range("2026-01-01", periods=15, freq="7D").tolist() + [pd.Timestamp("2026-01-15"), pd.Timestamp("2026-03-05")],
    "Region":     ["North", "South", "East", "West", "North", None, "East", "West", "South", "North", "East", "West", "South", "North", "East", "East", "North"],
    "Category":   ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery", "Electronics", "Clothing", None, "Grocery", "Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery", "Grocery"],
    "Product":    ["Phone", "Shirt", "Rice", "Laptop", "Jeans", "Oil", "TV", "Jacket", "Sugar", "Tea", "Camera", "Saree", "Flour", "Tablet", "Shoes", "Rice", "Tea"],
    "Units_Sold": [5, 10, 50, 2, np.nan, 30, 3, 8, 40, 25, 4, np.nan, 60, 6, 12, 50, 25],
    "Unit_Price": [20000, 800, 60, 55000, 1500, 150, np.nan, 2500, 45, 200, 30000, 3000, 40, 25000, np.nan, 60, 200],
}
df = pd.DataFrame(data)
print("RAW DATA:", df.shape)
print("Missing values:\n", df.isna().sum())
print("Duplicates:", df.duplicated().sum())

df = df.drop_duplicates().reset_index(drop=True)
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
print("\nAfter cleaning:", df.shape, "| Missing left:", int(df.isna().sum().sum()))

# Series arithmetic with index alignment (aligned on Order_ID)
units = df.set_index("Order_ID")["Units_Sold"]
price = df.set_index("Order_ID")["Unit_Price"]
df["Total_Sales"] = (units * price).values

print("\nFirst 3 rows via iloc:\n", df.iloc[:3])
print("\nHigh value orders (loc, Total_Sales > 50000):\n",
      df.loc[df["Total_Sales"] > 50000, ["Order_ID", "Product", "Total_Sales"]])
print("\nNorth region only:\n", df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])

print("\nGrouped by Region:\n",
      df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\nGrouped by Category:\n",
      df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\nDescribe:\n", df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

df.to_csv("clean_sales.csv", index=False)