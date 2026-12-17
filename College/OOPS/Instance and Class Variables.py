class Student:

    # Class variable
    college = "ABC College"

    def __init__(self, name, roll_no):
        # Instance variables
        self.name = name
        self.roll_no = roll_no

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("College:", Student.college)


# Creating objects
s1 = Student("Daksh", 101)
s2 = Student("Ram", 102)

print("Student 1 Details:")
s1.display()

print("\nStudent 2 Details:")
s2.display()