# Lambda with one argument
x = lambda a: a + 10
print(x(5))

# Lambda with two arguments
y = lambda a, b: a * b
print(y(5, 6))

# Lambda with three arguments
z = lambda a, b, c: a + b + c
print(z(5, 6, 2))

# Lambda inside another function
def myfunc(n):
    return lambda a: a * n

mydoubler = myfunc(2)
mytripler = myfunc(3)

print(mydoubler(11))
print(mytripler(11))

# Lambda with map()
numbers = [1, 2, 3]
result = [x * 2 for x in numbers]
print(result)