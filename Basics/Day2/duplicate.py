# Remove duplicate elements from a list.
# Method 1: Using a for Loop (Preserves Order — Best for Interviews)
numbers = [10, 20, 20, 30, 40, 10, 50]
unique_numbers = []

for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

print(unique_numbers)


# Method 2: Using dict.fromkeys() (Shortest Way That Keeps Order)
unique_numbers = list(dict.fromkeys(numbers))

print(unique_numbers)


# Method 3: Using set() (Fastest, But Does Not Keep Order)
unique_numbers = list(set(numbers))
print(unique_numbers)
