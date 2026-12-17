class Student:

    def __init__(self, marks):
        self.marks = marks

    # Overloading + operator
    def __add__(self, other):
        return self.marks + other.marks

    # Overloading - operator
    def __sub__(self, other):
        return self.marks - other.marks

    # Overloading * operator
    def __mul__(self, other):
        return self.marks * other.marks


# Creating objects
s1 = Student(80)
s2 = Student(20)

print("Addition:", s1 + s2)
print("Subtraction:", s1 - s2)
print("Multiplication:", s1 * s2)