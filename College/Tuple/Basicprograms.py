# Basic Tuple Operations

# 1. Creating a tuple
t = (10, 20, 30, 40, 50)
print("Original Tuple:", t)

# 2. Positive Indexing
print("Positive Indexing:", t[0])
print("Second Element:", t[1])

# 3. Negative Indexing
print("Negative Indexing:", t[-1])
print("Last Second Element:", t[-2])

# 4. Slicing
print("Slicing:", t[1:4])
print("First Three Elements:", t[:3])
print("Reverse Tuple:", t[::-1])

# 5. Length
print("Length:", len(t))

# 6. Maximum and Minimum
print("Maximum Value:", max(t))
print("Minimum Value:", min(t))

# 7. Sum
print("Sum:", sum(t))

# 8. Count
print("Count of 20:", t.count(20))

# 9. Index
print("Index of 30:", t.index(30))

# 10. Membership Operators
print("Is 20 Present?", 20 in t)
print("Is 60 Present?", 60 in t)

# 11. Concatenation
t2 = (60, 70, 80)
t3 = t + t2
print("Concatenation:", t3)

# 12. Repetition
print("Repetition:", t * 2)

# 13. Tuple Unpacking
a, b, c = (100, 200, 300)
print("Unpacking:", a, b, c)

# 14. Nested Tuple
nt = ((1, 2), (3, 4), (5, 6))
print("Nested Tuple:", nt)
print("Nested Element:", nt[1][0])

# 15. Convert Tuple into List
l = list(t)
print("Tuple to List:", l)

# 16. Convert List into Tuple
new_tuple = tuple(l)
print("List to Tuple:", new_tuple)

# 17. Comparing Tuples
x = (10, 20, 30)
y = (10, 20, 30)
print("Tuples Equal:", x == y)

# 18. Deleting Entire Tuple
del t2
print("Tuple t2 deleted successfully")
