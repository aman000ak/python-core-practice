# Find the largest and smallest element in a list.
numbers = [24, 7, 89, 12, 45, 3, 67]

largest = numbers[0]
smallest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num
    if num < smallest:
        smallest = num

print("Largest:", largest)  # Output: 89
print("Smallest:", smallest)  # Output: 3
