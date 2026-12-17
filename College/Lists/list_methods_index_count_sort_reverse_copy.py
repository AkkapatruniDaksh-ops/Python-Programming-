# Demonstration of List Methods

a = [5, 7, 5, 3, 1, 2]

print("Original List:", a)

# 1. index()
print("Index of 7:", a.index(7))

# 2. count()
print("Count of 5:", a.count(5))

# 3. sort()
a.sort()
print("After Sorting:", a)

# 4. reverse()
a.reverse()
print("After Reversing:", a)

# 5. copy()
b = a.copy()
b.append(10)

print("Original List:", a)
print("Copied List:", b)
