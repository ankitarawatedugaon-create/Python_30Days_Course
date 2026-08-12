# DAY 12 - WHILE LOOP

# 1 Basic While Loop

i = 1
while i <= 5:
    print(i)
    i += 1

# 2 Countdown

n = 5
while n > 0:
    print(n)
    n -= 1

# 3 Ask user until valid input

num = ""
while not num.isnumeric():
    num = input("Enter any value: ")
    print("Please enter only number")
print("Number accepted:", num)

# 4 Loop through list using while

items = ["apple", "banana", "grapes"]
i = 0
while i < len(items):
    print(items[i])
    i += 1

# Using break

x = 1
while x <= 10:
    if x == 5:
        break
    print(x)
    x += 1

# 6 Using continue

y = 0
while y < 10:
    y += 1
    if y % 2 == 0:
        continue
    print(y)

# 7 Password System (Advanced)

password = ""
attempts = 0

while password != "admin123" and attempts < 3:
    password = input("Enter password: ")
    attempts += 1
    if password == "admin123":
        print("Login Successful")
    else:
        print("Wrong password try again, Attempt count: ", attempts)
    if attempts == 3:
        print("3 Attempt Expired")
312