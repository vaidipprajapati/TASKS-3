# Check if two strings are Anagrams

s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

# Method 1: Using sorted()
if sorted(s1) == sorted(s2):
    print("True - Strings are Anagrams")
else:
    print("False - Not Anagrams")
