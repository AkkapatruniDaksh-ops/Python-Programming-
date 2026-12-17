# Tuple Looping Operations
t = (10, 20, 30, 40, 50)
print("Original Tuple:", t)

# 1. For Loop
print("\n1. For Loop")
for i in t:
    print(i)

# 2. For Loop using Range
print("\n2. For Loop using Range")
for i in range(len(t)):
    print(t[i])

# 3. While Loop
print("\n3. While Loop")
i = 0
while i < len(t):
    print(t[i])
    i = i + 1

# 4. Enumerate Function
print("\n4. Enumerate Function")
for index, value in enumerate(t):
    print("Index:", index, "Value:", value)

# 5. Reverse Loop
print("\n5. Reverse Loop")
for i in range(len(t)-1, -1, -1):
    print(t[i])

# 6. Loop with Step
print("\n6. Loop with Step")
for i in range(0, len(t), 2):
    print(t[i])

# 7. Nested Loop
print("\n7. Nested Loop")
t2 = (100, 200, 300)

for i in t:
    for j in t2:
        print(i, j)

# 8. Conditional Loop
print("\n8. Even and Odd Numbers")
for i in t:
    if i % 2 == 0:
        print(i, "is Even")
    else:
        print(i, "is Odd")

# 9. Sum using Loop
print("\n9. Sum of Tuple Elements")
total = 0
for i in t:
    total = total + i
print("Total:", total)

# 10. Find Maximum using Loop
print("\n10. Maximum Element")
maximum = t[0]
for i in t:
    if i > maximum:
        maximum = i
print("Maximum:", maximum)