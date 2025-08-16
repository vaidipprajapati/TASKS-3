# Check if one string is a substring of another

s1 = input("Enter the main string: ")
s2 = input("Enter the substring: ")

# Using 'in' operator
if s2 in s1:
    print("True - Substring found")
else:
    print("False - Substring not found")
