d = {"a": 1, "b": 2, "c": 3}

# pop()
print("Removed value:", d.pop("a"))
print("After pop:", d)

# popitem()
print("Removed pair:", d.popitem())
print("After popitem:", d)

# del
del d["b"]
print("After del:", d)

# clear()
d.clear()
print("After clear:", d)