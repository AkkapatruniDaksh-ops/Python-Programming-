# Parent class
class Parent:

    def __init__(self, name):
        self.name = name

    def display(self):
        print("Parent Name:", self.name)


# Child class
class Child(Parent):

    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

    def display(self):
        super().display()
        print("Child Age:", self.age)


# Creating object
obj = Child("Ravi", 18)

# Calling method
obj.display()