# DAY 19 - String, List & Number Functions(Set 2)

# STRING FUNCTION

text = "banana"
print(text.count("a"))

# ends with .py
print("hello.py".endswith(".py"))

# startswith
print("Sales_Report.csv".startswith("Sales"))

print("123".isdigit())
print("ABC".isalpha())
print("A1B2".isalnum())

# array form
print("line1\nline2\nline3".splitlines())

# LIST FUNCTIONS

# sorting
nums = [2, 4, 7, 3]
nums.sort()
print(nums)

# sort
fruits = ["banana", "apple", "orange"]
print(sorted(fruits))

# min & max
marks = [10, 40, 30]
print(min(marks), max(marks), sum(marks))

# count
mylist = [1, 4, 2, 9, 2, 1, 5, 1]
print(mylist.count(1))
print(mylist.index(2))

# next
a = [1, 2]
b = [3, 4]
a.extend(b)
print(a)

# NUMBER FUNCTIONS

print(round(3.678, 2))
print(abs(-59))
print(pow(3, 2))
print(divmod(10, 3))
print(sum([5, 5, 5], 5))

# PRACTICAL EXAMPLES
products = ["mobile", "laptop", "tablet"]
clean = [p.strip().title() for p in products]
clean.sort()
print(clean)

# next
emails = ["rohit@gmail.com", "harry@gmail.com"]
domains = [mail[mail.find("@")+1:] for mail in emails]
print(domains)

# next
mobiles = ["9883782768", "27838273827", "1625765"]
valid = [m for m in mobiles if  m.isdigit() and len(m)==10]
print(valid)