# Component class
class Department:

    def __init__(self, name):
        self.name = name

    def display(self):
        print("Department:", self.name)


# Main class
class College:

    def __init__(self, name, department):
        self.name = name
        self.department = department

    def display(self):
        print("College:", self.name)
        self.department.display()


# Creating Department object independently
d1 = Department("Computer Science")

# Passing Department object to College
c1 = College("ABC College", d1)

# Displaying details
c1.display()

# Department can exist independently
print("\nDepartment object:", d1.name)