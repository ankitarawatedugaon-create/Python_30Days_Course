# DAY 17 - RANGE + LOOPS

# print ("\n 1) Print 1 to 5")
for i in range(4, 10):
    print(i)

# even number (0-18)
for i in range (0, 20, 2):
    print(i)

# countdown from 10 to 1
for i in range (10, 0, -1):
    print(i)

# loop through list using index
items = ["pen", "book", "laptop"]
for i in range (len(items)):
    print(i, items[i])

# generate employee IDs
for i in range(1, 6):
    print("Enp", i)

# create year list
years = []
for y in range(2015, 2026):
    years.append(y)
    print(years)

# clean city names using range
cities = ["mumbai", "delhi", "pune"]
for i in range(len(cities)):
    cities[i] = cities[i].strip().title()
    print(cities)

# extract last 4 digits from IDs
ids = ["EMO-001122", "EMP-550044", "EMP-990011"]
for i in range(len(ids)):
    print(ids[i][-4:])