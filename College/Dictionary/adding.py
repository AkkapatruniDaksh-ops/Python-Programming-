d = {"a": 10, "b": 20}

# Adding using update()
d.update({"c": 30, "d": 40})
print("After update():", d)

# Adding using setdefault()
d.setdefault("e", 50)
print("After setdefault():", d)

# Existing key will not be changed
d.setdefault("a", 100)
print("After using existing key:", d)