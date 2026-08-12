# DAY - 15 - DICTIONARIES

student = {"name": "Ankita", "age": 20, "city": "Chapra"}
print(student)

# Accessing values
print(student["name"])
print(student["city"])

# Adding and Updating values
student["marks"] = 85
student["city"] = "Mumbai"
print(student)

# Removing
student.pop("age")
print(student)

# Dictionary methods
print(student.keys())
print(student.values())
print(student.items())
print(student.get("name"))

# Looping
for k in student:
    print(k, student[k])

# Nested dictionary
employees = {
    "E001": {"name": "Rohit", "city": "Pune"},
    "E002": {"name": "Ankita", "city": "Patna"}
}
print(employees["E001"]["name"])

# Mapping wrong - correct
mapper = {
    "mombai": "Mumbai",
    "kolkatta": "kolkata"
}
print(mapper["mombai"])


