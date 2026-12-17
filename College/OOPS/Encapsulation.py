class Student:

    def __init__(self, name, age, marks):
        # Public variable
        self.name = name

        # Protected variable
        self._age = age

        # Private variable
        self.__marks = marks

    def display(self):
        print("Name:", self.name)
        print("Age:", self._age)
        print("Marks:", self.__marks)

    # Getter method
    def get_marks(self):
        return self.__marks

    # Setter method
    def set_marks(self, marks):
        self.__marks = marks


# Creating object
s1 = Student("Ravi", 18, 90)

print("Student Details:")
s1.display()

# Accessing public variable
print("\nPublic Variable:", s1.name)

# Accessing protected variable (possible, but conventionally internal)
print("Protected Variable:", s1._age)

# Accessing private variable using getter
print("Private Variable:", s1.get_marks())

# Updating private variable using setter
s1.set_marks(95)

print("\nAfter Updating Marks:")
print("Updated Marks:", s1.get_marks())