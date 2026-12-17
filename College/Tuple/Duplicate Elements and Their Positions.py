# Tuple Duplicate Finder

t = (10, 20, 30, 20, 40, 50, 10, 20)

print("Original Tuple:", t)

# Count occurrences
n = int(input("Enter an element to count: "))
print("Number of occurrences:", t.count(n))

# Find first position
if n in t:
    print("First position:", t.index(n))
else:
    print("Element not found")

# Find another element
m = int(input("Enter another element: "))

if m in t:
    print("Count:", t.count(m))
    print("First position:", t.index(m))
else:
    print("Element not found")
