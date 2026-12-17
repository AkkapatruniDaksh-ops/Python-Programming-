class Student:

    college = "ABC College"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Instance Method
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

    # Class Method
    @classmethod
    def change_college(cls, new_college):
        cls.college = new_college

    # Static Method
    @staticmethod
    def message():
        print("Welcome to Python OOP")


# Creating object
s1 = Student("Ravi", 90)

print("Instance Method:")
s1.display()

print("\nClass Method:")
Student.change_college("XYZ College")
print("College:", Student.college)

print("\nStatic Method:")
Student.message()