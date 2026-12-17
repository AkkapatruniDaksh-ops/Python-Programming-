# Parent class
class Animal:
    pass


# Child class
class Dog(Animal):
    pass


# Creating objects
a = Animal()
d = Dog()

# Using isinstance()
print("isinstance():")

print(isinstance(a, Animal))
print(isinstance(d, Dog))
print(isinstance(d, Animal))

# Using issubclass()
print("\nissubclass():")

print(issubclass(Dog, Animal))
print(issubclass(Animal, Dog))