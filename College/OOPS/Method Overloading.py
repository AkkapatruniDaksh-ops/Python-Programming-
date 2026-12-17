class Calculator:

    # Method using default arguments
    def add(self, a, b=0, c=0):
        return a + b + c

    # Method using variable-length arguments
    def multiply(self, *args):
        result = 1
        for num in args:
            result = result * num
        return result


obj = Calculator()

# Using default arguments
print("Addition 1:", obj.add(10))
print("Addition 2:", obj.add(10, 20))
print("Addition 3:", obj.add(10, 20, 30))

# Using variable-length arguments
print("Multiplication 1:", obj.multiply(2, 3))
print("Multiplication 2:", obj.multiply(2, 3, 4))
print("Multiplication 3:", obj.multiply(2, 3, 4, 5))