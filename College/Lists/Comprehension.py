
# Original List
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print("Original List:", numbers)

# 1. Even Numbers
even = [x for x in numbers if x % 2 == 0]
print("Even Numbers:", even)

# 2. Odd Numbers
odd = [x for x in numbers if x % 2 != 0]
print("Odd Numbers:", odd)

# 3. Squares of Numbers
square = [x*x for x in numbers]
print("Squares:", square)

# 4. Numbers Greater Than 5
greater = [x for x in numbers if x > 5]
print("Numbers Greater Than 5:", greater)

# 5. Multiplication by 2
double = [x*2 for x in numbers]
print("Doubled Numbers:", double)
