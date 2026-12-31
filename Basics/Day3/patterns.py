# Print this pattern
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5
n = int(input("enter the number :"))
for i in range(1, n + 1):  # Outer loop for each row (1 to 5)
    for j in range(1, i + 1):  # Inner loop prints numbers from 1 to i
        print(j, end=" ")
    print()
