# Creating a class
class Student:

    # Constructor
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    # Method
    def display(self):
        print("Student Name:", self.name)
        print("Student Age:", self.age)
        print("Student Marks:", self.marks)


# Creating objects
s1 = Student("Daksh", 18, 90)
s2 = Student("Ram", 19, 95)

# Calling methods
print("Student 1 Details:")
s1.display()

print("\nStudent 2 Details:")
s2.display()