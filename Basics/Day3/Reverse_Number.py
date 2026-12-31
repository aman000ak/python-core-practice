# Reverse a number using a while loop.
n = int(input("Enter the value: "))


def reverse_number(n):
    reversed_num = 0

    # Handle negative numbers safely
    is_negative = n < 0
    n = abs(n)

    while n > 0:
        last_digit = n % 10  # Get the last digit
        reversed_num = reversed_num * 10 + last_digit  # Append it
        n = n // 10  # Remove the last digit

    return -reversed_num if is_negative else reversed_num


print(reverse_number(n))
