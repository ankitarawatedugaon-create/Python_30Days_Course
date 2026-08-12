import pandas as pd

# 1. LOAD CSV FILE

df = pd.read_csv("day24_Employee_Data.csv")
# print("\n --- Raw Data---")
# print(df.head())  # by default 5 aayega nhi to jitna amount dalenge utna aayega
# print(df)

# print("\n ---Output---")
# print("\n --- Bottom 5 rows")
# print(df.tail())

# 2. BASIC INFORMATION

# print("\n Shape:", df.shape)
# print("\nColumn:", df.columns)
# print(df.info())

# 3. CLEAN TEXT DATA (VERY IMPORTANT)

# # clean employee names
# df["EmployeeID"] = df["EmployeeID"].str.strip().str.title()
# # print(df.head())

# # clean department
# df["Department"] = df["Department"].str.strip().str.title()
# # print(df.head())

# # clean city
# df["City"] = df["City"].str.strip().str.title()
# # print(df.head())

# print("\n---Cleaned text columns---")
# print(df[["EmployeeID", "City", "Department"]].head())

# 4. REMOVE DUPLICATE

# print("\nDuplicate Rows:", df.duplicated().sum())
# df = df.drop_duplicates()
# print(df)

# 5. FILTER DATA

# employee from mumbai
# df["City"] = df["City"].str.strip().str.title()
mumbai_emp = df[df["City"] == "Mumbai"]
# print(mumbai_emp)

# Employees with Salary > 60000
# high_salary = df[df["Salary"]> 60000]
# print(high_salary.head())

# print("\nEmployeees from Mumbai:", mumbai_emp.shape[0])
# print("Employees with Salary > 60000:", high_salary.shape[0])

# 6. SHORT DATA

# Short by salary (desc)
# df_sorted_salary = df.sort_values("Salary", ascending=True)
# print(df_sorted_salary.head())

# Sort by joining year
# df_sorted_year = df.sort_values("JoiningYear")
# print(df_sorted_year.head())

# 7. ADD NEW COLUMNS

# Salery Category
# df["Salary_Category"] = df["Salary"].apply(
#     lambda x: "High" if x >= 60000 else "Medium" if x >= 50000 else "Low"
# )
# print(df.head())

# Experience (years)
# df["Exerience"] = 2025 - df["JoiningYear"] 
# print(df.head())

# 8. GROUP BY OPERATIONS

# Average Salary by Department
# avg_salary_dept = df.groupby("Department")["Salary"].mean()
# print(avg_salary_dept.head())

# Total salary by city
# total_salary_city = df.groupby("City")["Salary"].sum()
# print(total_salary_city)

# Employee Count by Department
# count_dept = df.groupby("Department")["EmployeeID"].count()
# print(count_dept.head())

# 9. EXPORT CLEANED DATA 

# Sort by salary (Descending)
df_sorted_salary = df.sort_values("Salary", ascending=False)
print(df_sorted_salary.head())
df_sorted_salary.to_csv("day24_Employee_Data.csv", index=False)