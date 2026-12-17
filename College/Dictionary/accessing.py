d = {"a": 1, "b": 2}

# get()
print("Value:", d.get("a"))
print("Missing key:", d.get("z", 0))

# keys()
print("Keys:", list(d.keys()))

# values()
print("Values:", list(d.values()))

# items()
print("Items:", list(d.items()))