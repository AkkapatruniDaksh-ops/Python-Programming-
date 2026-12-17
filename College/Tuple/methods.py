# Tuple Methods

t = (10, 20, 30, 20, 40, 20, 50, 30)

print("Original Tuple:", t)

# 1. count()
# Counts how many times an element occurs
print("Count of 20:", t.count(20))
print("Count of 30:", t.count(30))
print("Count of 100:", t.count(100))

# 2. index()
# Returns the position of the first occurrence
print("Index of 20:", t.index(20))
print("Index of 30:", t.index(30))
print("Index of 50:", t.index(50))

# index() with start and end positions
print("Index of 20 after position 2:", t.index(20, 2))
