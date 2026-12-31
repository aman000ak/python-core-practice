# List:  to store  multiple variable in single varable

# MyList = [14, 52, 14, 25, 84, 26]
# print(MyList)
# print(type(MyList))

# type to store in list
# int string float any type data is allowed in list
# Amn = ["aman", 556, "asassa", 45.0]
# print(Amn)


# Index position on List
# x = [54, 56, 66, 23, 61]
# inside it all called Eliment of list every element has position which strats from 0
# print(x)
# in this 0 position of 54
# print(x[0])
# lenth is 5 but posiition is 0to4
# print(x[-1])
# output: 61


# iterating through a List
# x = [54, 56, 66, 23, 61]
# for i in range(0, len(x)):
#     print(x[i], end=" ")
# Iterated by Value
# x = [54, 56, 66, 23, 61]
# for v in x:
#     print(v, end=" ")


# Just print even numbers
# A = [21, 51, 42, 7, 4, 5, 3, 62, 95, 12, 51]
# for i in A:
#     if i % 2 == 0:
#         print(i, end=" ")

# function and method of list
# A = [21, 51, 42, 7, 4, 5, 3, 62, 95, 12, 51]

# print(len(A))
# print(sum(A))
# print(max(A))
# print(min(A))

# Mutable  data tyoe and Immutable data type
# List is mutable which can be changed we can apply methods on it and
# we can update it after even declaring
# Overrite is allowed in python
# A.append(100)
# A.append("Aman")
# A.insert(2, "Tommy")
# A.insert(1, " ")
# A.pop()
# A.pop(1)  # remove by position
# A.remove("Tommy")
# del A[0]  # it is all rounder and inlist u can delete by index
# A[3] = 101
# # A.clear()
# print(A)
# m = int(input("Enter number :"))
# result = []
# for i in range(0, m):
#     num = int(input(f"Enter value at position {i} = "))
#     result.append(num)
# print(result)

# old = int(input("Enter a number : "))
# new = int(input("Enter a number : "))
# for i in range(0, len(result)):
#     if result[i] == old:
#         result[i] = new
#     print(result)
# A = [21, 51, 42, 7, 4, 5, 4, 3, 12, 5, 3, 62, 95, 12, 51]

# let's study about more function and method in list
# A.sort(reverse=True)
# A.extend([25, 16, 48])
# r = A.count(51)
# B = A
# # same memory assign because its mutable
# print(A)
# print(id(A))
# print(B)
# print(id(B))

# B = A.copy()
# # Defferent memory assigned because new varible copied the list
# print(A)
# print(id(A))
# print(B)
# print(id(B))


# Membership operators *value in list*  and *value not in list*
# check the value is avilable in list or not
# print(42 not in A)
# print(5 in A)
# B = [21, 51, 42, 5, 1516, 25, 7, 8, 5, 3, 17, 15, 84, 65, 21]
# result = []
# for i in A:
#     if i in B:
#         if i not in result:
#             result.append(i)
# print(result)
# finding econd largest number
# largest = float("-inf")
# second_largest = float("-inf")
# for num in B:
#     if num > largest:
#         second_largest = largest
#         largest = num
#     elif num > second_largest and num < largest:
#         second_largest = num
# print(second_largest)


# Product Number  of All the elements in list
# product = 1
# for num in B:
#     product *= num
# print(product)


# print all the Prime number in list
# for num in B:
#     factor = 0
#     for i in range(1, num + 1):
#         if num % i == 0:
#             factor += 1
#     if factor == 2:
#         print(num, end=" ")

# list comprehention in list
# my_list = [i for i in range(1, 101)]
# my_list = ["Aman" for i in range(1, 10)]
# my_list = [i % 2 for i in range(1, 10)]
# # what to add condition used before loop with else importent
# my_list = ["Even" if i % 2 == 0 else "odd" for i in range(1, 10)]
# # when to add condition used after loop else not importent
# my_list = [i for i in range(1, 31) if i % 2 == 0]
# print(my_list)

# List Slicing in python
# B = [21, 51, 42, 5, 1516, 25, 7, 8, 5, 3, 17, 15, 84, 65, 21]
# b = B[0:4]
# b = B[0:8:2]
# c = B[8:0:-2]
# print(c)
