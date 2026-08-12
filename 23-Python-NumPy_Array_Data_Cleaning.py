import numpy as np

print("=== Creating Arrays ===")
arr = np.array([10, 20, 30])
print(arr)

print("\n=== Indexing & slicing ===")
print(arr[1])
print(arr[0:1])

print("\n=== Vectorized Operations ===")
print(arr + 10)
print(arr * 2)
print(arr ** 2)

print("\n=== NumPy Functions ===")
print(arr.sum())
print(arr.mean())
print(arr.min(), arr.max())

print("\n=== Data Cleaning Examples ===")
data = np.array([10, -20, 30, -40, 50])
clean = data[data >= 0]
print("Cleaned:", clean)

marks = np.array([80, 90, -1, 75, -1, 60])
marks[marks == -1] = marks [marks != -1].mean()
print("Filled Missing:", marks)

cities = np.array(["  mumbai", "PUNE", "DelHI", "  mUMbai"])
cities = np.char.strip(cities)
cities = np.char.title(cities)
print(cities)

