# Print the Fibonacci series up to N terms.
n = int(input("enter the number :"))
fibonacci = []
for i in range(n):
    if i == 0:
        fibonacci.append(0)
    elif i == 1:
        fibonacci.append(1)
    else:
        next_term = fibonacci[i - 1] + fibonacci[i - 2]
        fibonacci.append(next_term)

print(fibonacci)
