# Multiplication Table Program

n = int(input("Enter a number: "))

print(f"Multiplication Table of {n}")
for i in range(1, 11):   # loop from 1 to 10
    print(f"{n} x {i} = {n*i}")
