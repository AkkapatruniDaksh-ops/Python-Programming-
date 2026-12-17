# 1. add()
set1 = {"apple", "banana", "cherry"}
set1.add("orange")
print("Add:", set1)


# 2. update()
set1 = {"apple", "banana", "cherry"}
set2 = {"mango", "papaya"}
set1.update(set2)
print("Update:", set1)


# 3. remove()
set1 = {"apple", "banana", "cherry"}
set1.remove("banana")
print("Remove:", set1)


# 4. discard()
set1 = {"apple", "banana", "cherry"}
set1.discard("banana")
print("Discard:", set1)


# 5. pop()
set1 = {"apple", "banana", "cherry"}
x = set1.pop()
print("Pop removed:", x)
print("After pop:", set1)


# 6. clear()
set1 = {"apple", "banana", "cherry"}
set1.clear()
print("Clear:", set1)


# 7. union()
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}
z = x.union(y)
print("Union:", z)


# 8. intersection_update()
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}
x.intersection_update(y)
print("Intersection Update:", x)


# 9. intersection()
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}
z = x.intersection(y)
print("Intersection:", z)


# 10. symmetric_difference_update()
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}
x.symmetric_difference_update(y)
print("Symmetric Difference Update:", x)


# 11. symmetric_difference()
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}
z = x.symmetric_difference(y)
print("Symmetric Difference:", z)