# Swap two numbers without using a third variable

a = int(input("Enter first number (a): "))
b = int(input("Enter second number (b): "))

print(f"Before Swapping: a = {a}, b = {b}")

# Method 1: Using arithmetic operations
a = a + b
b = a - b
a = a - b

print(f"After Swapping: a = {a}, b = {b}")
