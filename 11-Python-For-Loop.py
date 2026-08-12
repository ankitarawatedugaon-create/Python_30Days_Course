# DAY 11 - For Loop

# 1 Basic Loop
for a in range(1, 11):
    print(a)

# 2 Print Character
word = "Python"

for alphabet in word:
    print(alphabet)

word2 = "SQL"
for j in range(1, 11):
    print(word2)

# 3 Loop through list
items = ["pen", "book", "laptop"]
for item in items:
    print(item)

# 4 Even number
for n in range(0, 20, 2):
    print(n)

# 5 Total calculation
marks = [78, 82, 90, 11]
total = 0
for m in marks:
    total +=m     # total = total + m
print("Total:", total)

# 6 Clean city names
cities = ["Mumbai", "pune", "chennai"]
cleaned = []
for c in cities:
    cleaned.append(c.strip().title())
print(cleaned)

# strip() → Removes extra spaces from the beginning and end of the string
# title() → Converts the first letter of each word to uppercase and the remaining letters to lowercase.

# Loop with If condition
nums =[5, 12, 3, 18, 7]
for n in nums:
    if n > 10:
        print(n, "is greater than 10")
    else:
        print(n, "is not  greater than 10")


# 8 Extract last digits from IDs
ids = ["EMP-001122", "EMP-889900"]
for emp in ids:
    print(emp[-4:])