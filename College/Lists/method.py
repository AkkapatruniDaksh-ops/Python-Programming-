
mylist = [10, 20, 30, 40, 50]

print("Original List:", mylist)

# 1. APPENDING
mylist.append(60)
print("After append():", mylist)

# 2. INSERTING
mylist.insert(2, 25)
print("After insert():", mylist)

# 3. EXTENDING
mylist.extend([70, 80, 90])
print("After extend():", mylist)

# 4. REMOVING
mylist.remove(25)
print("After remove():", mylist)

# 5. POPPING
mylist.pop()
print("After pop():", mylist)

# 6. POPPING USING INDEX
mylist.pop(1)
print("After pop(index):", mylist)

# 7. DELETING USING DEL
del mylist[0]
print("After del:", mylist)

# 8. CLEARING
mylist.clear()
print("After clear():", mylist)

# 9. ADDING ELEMENTS AGAIN
mylist.extend([40, 10, 30, 20, 10])

# 10. SORTING
mylist.sort()
print("After sort():", mylist)

# 11. SORTING IN REVERSE ORDER
mylist.sort(reverse=True)
print("After reverse sorting:", mylist)

# 12. REVERSING
mylist.reverse()
print("After reverse():", mylist)

# 13. COUNTING
print("Count of 10:", mylist.count(10))

# 14. FINDING INDEX
print("Index of 20:", mylist.index(20))

# 15. COPYING
newlist = mylist.copy()
print("Copied List:", newlist)

# 16. LENGTH
print("Length of list:", len(mylist))

# 17. MAXIMUM
print("Maximum value:", max(mylist))

# 18. MINIMUM
print("Minimum value:", min(mylist))

# 19. SUM
print("Sum of elements:", sum(mylist))

# 20. DELETING COMPLETE LIST
del mylist
print("List deleted successfully")