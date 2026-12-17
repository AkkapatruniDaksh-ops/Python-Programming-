# Tuple Multiplication
# First Tuple
t1 = (10, 20, 30, 40)

# Second Tuple
t2 = (2, 3, 4, 5)

print("First Tuple:", t1)
print("Second Tuple:", t2)

# 1. Tuple Repetition
print("\nTuple Repetition:")
print(t1 * 2)

# 2. Element-wise Multiplication
print("\nElement-wise Multiplication:")
result = (
    t1[0] * t2[0],
    t1[1] * t2[1],
    t1[2] * t2[2],
    t1[3] * t2[3]
)
print("Multiplication Result:", result)

# 3. Multiply Tuple with a Single Number
print("\nMultiply with Number:")
print(t2[0] * 5)
print(t2[1] * 5)
print(t2[2] * 5)
print(t2[3] * 5)