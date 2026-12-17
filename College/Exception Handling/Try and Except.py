# Example 1: ZeroDivisionError
try:
    a = 10
    b = 0
    print(a / b)
except ZeroDivisionError:
    print("Cannot divide by zero")


# Example 2: ValueError
try:
    num = int(input("Enter a number: "))
    print("Number:", num)
except ValueError:
    print("Please enter a valid integer")


# Example 3: Multiple exceptions
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Result:", a / b)

except ValueError:
    print("Enter numbers only")

except ZeroDivisionError:
    print("Cannot divide by zero")


# Example 4: General exception
try:
    print(10 / 0)
except Exception as e:
    print("Error:", e)