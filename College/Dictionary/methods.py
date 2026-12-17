# Creating a dictionary
d = {"a": 1, "b": 2}
print("Original dictionary:", d)

# 1. get()
print("Get value:", d.get("a"))
print("Missing key:", d.get("z", 0))

# 2. keys()
print("Keys:", list(d.keys()))

# 3. values()
print("Values:", list(d.values()))

# 4. items()
print("Items:", list(d.items()))

# 5. update()
d.update({"c": 3, "a": 9})
print("After update:", d)

# 6. setdefault()
d.setdefault("d", 4)
print("After setdefault:", d)

# 7. pop()
print("Popped value:", d.pop("a"))
print("After pop:", d)

# 8. popitem()
print("Popped item:", d.popitem())
print("After popitem:", d)

# 9. fromkeys()
keys = ["x", "y", "z"]
d2 = dict.fromkeys(keys, 0)
print("Fromkeys:", d2)

# 10. clear()
d.clear()
print("After clear:", d)

# 11. copy()
d = {"a": 1, "b": 2}
d2 = d.copy()
d2["a"] = 9
print("Original dictionary:", d)
print("Copied dictionary:", d2)