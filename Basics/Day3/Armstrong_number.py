# Armstrong number.
num = int(input("Enter a number: "))

# Count total digits
num_digits = len(str(abs(num)))
temp = num
total = 0

while temp > 0:
    digit = temp % 10  # Extract last digit
    total += digit**num_digits  # Raise to power of total digits and add
    temp //= 10  # Remove last digit

if num >= 0 and total == num:
    print(f"{num} is an Armstrong number.")
else:
    print(f"{num} is not an Armstrong number.")
