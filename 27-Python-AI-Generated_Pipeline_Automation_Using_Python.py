import pandas as pd

# ==========================
# Load CSV File
# ==========================
df = pd.read_csv("raw_sales_data.csv")

# ==========================
# 1. Clean Customer Names, City & State
# ==========================
df["Customer_Name"] = df["Customer_Name"].astype(str).str.strip().str.title()
df["City"] = df["City"].astype(str).str.strip().str.title()
df["State"] = df["State"].astype(str).str.strip().str.title()

# ==========================
# 2. Remove Duplicate Orders
# ==========================
df = df.drop_duplicates(subset="Order_ID")

# ==========================
# 3. Convert Numeric Columns
# ==========================
numeric_cols = ["Quantity", "Unit_Price", "Discount"]

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Remove rows with missing numeric values
df = df.dropna(subset=numeric_cols)

# ==========================
# 4. Calculate Total Sales
# ==========================
df["Total_Sales"] = (df["Quantity"] * df["Unit_Price"]) - df["Discount"]

# ==========================
# 5. Categorize Orders
# ==========================
def order_category(sales):
    if sales >= 10000:
        return "High"
    elif sales >= 5000:
        return "Medium"
    else:
        return "Low"

df["Order_Value"] = df["Total_Sales"].apply(order_category)

# ==========================
# 6. Summary Reports
# ==========================

# Total Sales by City
city_summary = (
    df.groupby("City", as_index=False)["Total_Sales"]
      .sum()
)

# Total Sales by Product Category
category_summary = (
    df.groupby("Product_Category", as_index=False)["Total_Sales"]
      .sum()
)

# ==========================
# 7. Sort in Descending Order
# ==========================
city_summary = city_summary.sort_values(
    by="Total_Sales",
    ascending=False
)

category_summary = category_summary.sort_values(
    by="Total_Sales",
    ascending=False
)

# ==========================
# 8. Export CSV Files
# ==========================
df.to_csv("Cleaned_Sales_Data.csv", index=False)
city_summary.to_csv("Sales_By_City.csv", index=False)
category_summary.to_csv("Sales_By_Product_Category.csv", index=False)

# ==========================
# Display Results
# ==========================
print("\n===== Cleaned Data =====")
print(df.head())

print("\n===== Sales By City =====")
print(city_summary)

print("\n===== Sales By Product Category =====")
print(category_summary)

print("\nCSV files exported successfully!")