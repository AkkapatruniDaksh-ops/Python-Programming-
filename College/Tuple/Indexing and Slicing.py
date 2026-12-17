# Tuple Indexing and Slicing
t = (10, 20, 30, 40, 50, 60, 70, 80)
print("Original Tuple:", t)

# 1. Positive Indexing
print("\nPositive Indexing")
print(t[0])
print(t[1])
print(t[2])
print(t[3])

# 2. Negative Indexing
print("\nNegative Indexing")
print(t[-1])
print(t[-2])
print(t[-3])
print(t[-4])

# 3. Basic Slicing [start:end]
print("\nBasic Slicing")
print(t[1:5])
print(t[2:6])
print(t[0:4])

# 4. Slicing without Start
print("\nWithout Start")
print(t[:4])
print(t[:6])

# 5. Slicing without End
print("\nWithout End")
print(t[3:])
print(t[5:])

# 6. Complete Tuple
print("\nComplete Tuple")
print(t[:])

# 7. Negative Slicing
print("\nNegative Slicing")
print(t[-5:-1])
print(t[-6:-2])

# 8. Step Slicing
print("\nStep Slicing")
print(t[::2])
print(t[::3])
print(t[1::2])

# 9. Reverse Tuple
print("\nReverse Tuple")
print(t[::-1])

# 10. Reverse with Range
print("\nReverse with Range")
print(t[6:1:-1])
print(t[7:2:-1])

# 11. Negative Step
print("\nNegative Step")
print(t[::-2])
print(t[6:0:-2])
