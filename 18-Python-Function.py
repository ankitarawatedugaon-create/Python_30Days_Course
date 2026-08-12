# DAY 18 - FUNCTION (def, return)

# Crete function
def greet():
    print("Hello Python learners")

greet()

# Crete function
def welcome(name):
    print("Welcome", name)

welcome("Ankita")

# Crete function

def add(a, b):
    print("a + b:", a+b)

add(20, 30)

# return concept
def add(a, b):
    return a + b

def multiple(x):
    return x * 2

result = multiple(add(10, 30))
print(result)

# use strip() & title()
def clean_text(value):
    return value.strip().title()

output = clean_text("mumbai")
print(output)

# next
def fix_city(city):
    city = city.lower().strip()
    city = city.replace("mumbai", "Mumbai")
    city = city.replace("kolkatta", "Kolkata")
    return city.title

print(fix_city("mumbai"))

# year code
def get_year(code):
    return code[-4:]

print(get_year("laptop-2024"))

# check valid email
def is_valid_email(email):
    return "@" in email and "." in email

print(is_valid_email("tet@gmail.com"))

# min & max
def stats(nums):
    return min(nums), max(nums), sum(nums)/len(nums)

print(stats([10, 30, 20]))

# next
def clean_list(values):
    cleaned = []
    for v in values:
        cleaned.append(v.strip().title())
        return cleaned
    
print(clean_list(["delhi", "mumbai", "pune"]))