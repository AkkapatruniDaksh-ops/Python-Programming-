class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    # __str__() method
    def __str__(self):
        return f"Student Name: {self.name}, Age: {self.age}"

    # __repr__() method
    def __repr__(self):
        return f"Student('{self.name}', {self.age})"


# Creating object
s1 = Student("Ravi", 18)

# Calling __str__()
print("Using str():")
print(str(s1))

# Calling __repr__()
print("\nUsing repr():")
print(repr(s1))