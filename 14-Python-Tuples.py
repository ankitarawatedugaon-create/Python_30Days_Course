# DAY 14 - TUPLES

# Create tuple
fruits = ("Apple", "Banana", "Mango")
print(fruits)

# Indexing
print(fruits[0])
print(fruits[-1])

# Slicing
nums = (10, 20, 30, 40, 50)
print(nums[1:4])

# Looping
colors = ("red", "blue", "green")
for c in colors:
    print(c)

# Tuple length
print(len(colors))

# Concatenation
a = (1, 2)
b = (3, 4)
print(a + b)

# Packing and Unpacking
data = ("laptop", "45000", "black")
product, price, color = data
print(product, price, color)

# Nested tuples inside list
employees = [("E001", "Ankita", "Pune"), ("E002", "Ram", "Mumbai")]
for eid, name, city in employees:
    print(eid, name, city)