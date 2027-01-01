# 1. What is a function?
# A function is a reusable block of code that performs a particular task.

# Imagine you are creating a calculator. Instead of writing
# addition logic repeatedly, create one function and use it whenever required.


# def add(a, b):
#     sum = a + b
#     print(sum)


# add(10, 30)
# add(145, 15)

# def function_name(parameters):
# Code
# return result

# - def creates a function.
# - function_name is its name.
# - parameters are inputs.
# - return sends the result back.

# Multiple arguments using *args
# def calculate_total(*numbers):
#     print(sum(numbers))


# calculate_total(10, 20, 30, 40)
# *args collects multiple positional arguments into a tuple.


# Multiple keyword arguments using **kwargs
# def profile(**detials):
#     print(detials)
# profile(name="Aman", job="Ai scientist", salary="8000000")


# Return statement
# This is one of the most important concepts.

# print() displays something.
# return gives a value back to the place where the function was called.
# def add(a, b):
#     return a + b


# result = add(10, 20)

# print(result)


# Lambda functions
# A lambda is a small anonymous function, generally used for short operations.
# Normal function:
def square(n):
    return n * n


# Lambda version:
square = lambda x: x * x
print(square(5))

add = lambda a, b: a + b
print(add(10, 20))

even = lambda x: x % 2 == 0
print(even(8))

maximum = lambda a, b: a if a > b else b
print(maximum(10, 20))

# Map function
# map() applies a function to every item in an iterable.

# Example: Double every number.

numbers = [1, 2, 3, 4, 5, 6]
result = map(lambda x: x * 2, numbers)
print(list(result))

# Another example: Convert names to uppercase.
names = ["aman", "rahul", "rohit"]

result = map(str.upper, names)

print(list(result))


# Filter function
# filter() selects items that satisfy a condition.

# Example: Find even numbers.
numbers = [1, 2, 3, 4, 5, 6, 7, 8]

result = filter(lambda x: x % 2 == 0, numbers)

print(list(result))

# Reduce function
# reduce() repeatedly combines items into one final result.

# It comes from the functools module.

# Example: Calculate the sum.
# from functools import reduce

# num = [1, 2, 3, 4, 5, 6]
# res = reduce(lambda a, b: a + b, num)
# print(res)
