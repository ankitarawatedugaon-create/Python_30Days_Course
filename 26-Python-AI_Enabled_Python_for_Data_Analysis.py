import pandas as pd
from datetime import datetime

# Load the CSV file
df = pd.read_csv("day24_Employee_Data.csv")

# 1. Clean names and cities
# df["Name"] = df["Name"].str.strip().str.title()
# df["City"] = df["City"].str.strip().str.title()

# # 2. Remove duplicates
df = df.drop_duplicates()
print(df)

# # 3. Add Experience column
# current_year = datetime.now().year
# df["Experience"] = current_year - df["Joining_Year"]

# # Display the cleaned DataFrame
# print(df)

# # Optional: Save the cleaned data
# df.to_csv("day24_Employee_Data_Cleaned.csv", index=False)