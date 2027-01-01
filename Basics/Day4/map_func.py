# Use map() to square every number in a list.
numbers = [1, 2, 3, 4, 5]

result = map(lambda x: x * 2, numbers)

print(list(result))


names = ["aman", "rahul", "rohit"]

res = map(str.upper, names)

print(list(res))
