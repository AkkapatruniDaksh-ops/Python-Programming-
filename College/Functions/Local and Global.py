# Global variable
x = 5

# Local variable
def myfunc():
    x = 1
    print("Local variable:", x)

myfunc()
print("Global variable:", x)


# Using global keyword
def change():
    global y
    y = "fantastic"

change()
print("Python is", y)


# Using global variable inside function
word = "awesome"

def show():
    print("Python is", word)

show()