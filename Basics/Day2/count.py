# Count the number of vowels in a string
# Method 1: Using a for Loop (Best for Python Core Basics)
text = "Python Programming"
vowels = "aeiouAEIOU"
count = 0
for char in text:
    if char in vowels:
        count += 1
print("Number of vowels:", count)


# Method 2: Using sum() with a Generator Expression (Shortest Pythonic Way)
text = "Python Programming"
count = sum(1 for char in text if char.lower() in "aeiou")

print("Number of vowels:", count)
