# Check whether a number is prime.
n = int(input("Enter the number :"))
if n < 2:
    print("Not prime")
else:
    is_prime = True
    for i in range(2, int(n**0.5) + 1):
        if n % 2 == 0:
            is_prime = False
            break
if is_prime:
    print("number is prime")
else:
    print("Not prime")
