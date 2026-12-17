class Student:

    # Constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age
        print("Constructor called")

    # Method
    def display(self):
        print("Student Name:", self.name)
        print("Student Age:", self.age)

    # Destructor
    def __del__(self):
        print("Destructor called")


# Creating object
s1 = Student("Ravi", 18)

# Calling method
s1.display()

# Deleting object
del s1

print("Program completed")