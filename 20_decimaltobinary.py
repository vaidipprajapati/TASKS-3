# Decimal to Binary Conversion

n = int(input("Enter a decimal number: "))

# Method 1: Using built-in function
binary = bin(n)[2:]   # [2:] to remove '0b' prefix
print("Binary (using bin function):", binary)