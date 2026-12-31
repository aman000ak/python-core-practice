# Count the number of digits in an integer.
n = int(input("Enter the number : "))
count = 0
is_negative = n < 0
n = abs(n)
while n > 0:
    n = n // 10
    count += 1
print(count)
