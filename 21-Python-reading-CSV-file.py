import csv

# comma seperated values
# Read entire CSV
with open("day21_sales_data.csv") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

# Read with DictReader
with open("day21_sales_data.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["product"], row["Customer_Name"])

# Total sales
total = 0
with open("day21_sales_data.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        total += int(row["price"])*int(row["quantity"])
print("total sales:", total)

# Filter by quality
Standard = []
with open("day21_sales_data.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row["quality"] == "Standard":
            Standard.append(row)
print(Standard)