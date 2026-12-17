
numbers = [50, 20, 10, 40, 30, 60]

print("Original List:", numbers)

# 1. Ascending Order
numbers.sort()
print("Ascending Order:", numbers)

# 2. Descending Order
numbers.sort(reverse=True)
print("Descending Order:", numbers)

# 3. Sorted Function
newlist = sorted(numbers)
print("Using sorted():", newlist)

# 4. Reverse List
numbers.reverse()
print("Reversed List:", numbers)
