# Recursion example 1
def tri_recursion(k):
    if k > 0:
        result = k + tri_recursion(k - 1)
        print(result)
        return result
    else:
        return 0

print("Recursion Example:")
tri_recursion(6)


# Recursion example 2 – Factorial
def factorial(n):
    if n <= 1:
        return 1
    else:
        return n * factorial(n - 1)

print("Factorial:", factorial(5))