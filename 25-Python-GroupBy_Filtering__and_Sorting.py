import pandas as pd

# Load cleaned employee data
df = pd.read_csv("day24_Employee_Data.csv")

print("\n---Data Loaded---")
print(df.head())

# FILTERING

# Employee from Mumbai
# df["City"] = df["City"].str.strip().str.title()
# mumbai_emp = df[df["City"] == "Mumbai"]
# print(mumbai_emp)

# High Salary employee
# high_salary = df[df["Salary"] > 60000]
# print(high_salary)

# # Multiple conditions
# mumbai_high = df[(df["City"] == "Mumbai") & (df["Salary"] > 60000)]
# print(mumbai_high)

# # Using isin()
# IT_and_Finance = df[df["Department"].isin(["IT", "Finance"])]
# print(IT_and_Finance)

# # Advance Sorting

# # sort by department then salary
# df["City"] = df["City"].str.strip().str.title()
# df_sorted_multi = df.sort_values(["Department", "Salary"], ascending=[True, False])
# print(df_sorted_multi)

# GROUP BY OPERATIONS



# # Multiple aggregations
# salary_stats = df.groupby("Department")["Salary"].agg(["min", "max", "mean", "count"])
# print("\nSalry Stats:")
# print(salary_stats)

# SORT GROUPBY RESULT

avg_salary_dept = df.groupby("Department")["Salary"].mean()
sorted_avg_salary = avg_salary_dept.sort_values(ascending=False)
print(sorted_avg_salary)