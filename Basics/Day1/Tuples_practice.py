# Tuples in python
# it is immputable* we cant change the data of tuple after declaring
my_Tuple = (15, 21, 51, 85, 64)
print(my_Tuple[2])
a = my_Tuple.count(15)
print(a)

# tuple to list
my_list = list(my_Tuple)
print(my_list)
# list to tuple
my_Tuple = tuple(my_list)
print(my_Tuple)
