# Find Second Largest Number in a List

numbers = [10, 25, 47, 36, 89, 89, 12]

unique_numbers = list(set(numbers))   # remove duplicates
unique_numbers.sort(reverse=True)     # sort in descending order

if len(unique_numbers) >= 2:
    print("Second Largest Number:", unique_numbers[1])
else:
    print("List does not have a second largest number")
