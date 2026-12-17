# Positional arguments
def display(name, age):
    print(name, age)

display("Ravi", 18)

# Keyword arguments
display(age=18, name="Ravi")

# Default arguments
def country(name="India"):
    print("I am from", name)

country()
country("Japan")

# Arbitrary positional arguments (*args)
def total(*numbers):
    print(sum(numbers))

total(10, 20, 30)

# Arbitrary keyword arguments (**kwargs)
def person(**data):
    print(data["fname"])
    print(data["lname"])

person(fname="Ravi", lname="Kumar")

# List as an argument
def fruits_list(food):
    for x in food:
        print(x)

fruits = ["Apple", "Banana", "Cherry"]
fruits_list(fruits)