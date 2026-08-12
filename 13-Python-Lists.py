# DAY - 13 LISTS

# Create lists
#            1        2         3
fruits = ["Apple", "Guava", "Orange"]
#            -3       -2        -1
print(fruits)

# Indexing

print(fruits[0])
print(fruits[-2])

# Update list
fruits[1] = "Banana"
print(fruits)

# Add items
fruits.append("Grapes")
fruits.insert(1, "Papaya")
print(fruits)

# Remove items
fruits.remove("Banana")
fruits.pop()
print(fruits)

# Slicing
nums = [10, 20, 30, 40, 50]
print(nums[:4])
print(nums[-3:])

# Looping
for f in fruits:
    print("fruit:", f)

# Clean city names
raw = ["mUmbai", "DeLhi", "Pune"]
clean = []
for c in raw:
    clean.append(c.strip().title())
    print(clean)

# Replace wrong pellings
wrong = ["Kolkata", "Bengluru"]
fixed = []
for c in wrong:
    c = c.replace("Kolkata", "kolkatta").replace("Bengluru", "Bengaluru")
    fixed.append(c)
print(fixed)