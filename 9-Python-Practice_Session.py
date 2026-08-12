# # 9-Python-Nested If and Multiple conditions

# print("Check your Elligibility")

# age = int(input("Enter your age :"))

# if age > 18:
#     id_no = int(input("Enter your id n0 :"))
#     if id_no == 1788:
#         print("You can enter")
#     else:
#         print("Wrong ID number")
# else:
#     print("you are underage.")

# # Multiple conditions (and)

# age = int(input("Enter your age"))
# residence = input("Are you Indian? : ")

# if age >= 18 and residence == "yes":
#     print("Eligible to drive")
# else:
#     print("Eligible to drive")

# Multiple conditions (or)

age = int(input("Enter your age"))
residence = input("do you have licence : ")

if age >= 18 or residence == "yes":
    print("Eligible to register")
else:
    print("Eligible to register")