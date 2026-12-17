# Example 1: Using try, except and else

try:
    a = 10
    b = 2
    result = a / b

except ZeroDivisionError:
    print("Cannot divide by zero")

else:
    print("Division result:", result)


# Example 2: Using finally

try:
    num = 10
    print("Number:", num)

except Exception:
    print("An error occurred")

finally:
    print("Finally block executed")


# Example 3: Using try, except, else and finally

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result = a / b

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Please enter valid numbers")

else:
    print("Result:", result)

finally:
    print("Program execution completed")