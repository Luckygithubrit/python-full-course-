# typecasting is the process of converting a variable from one data type to another. In Python, there are several built-in functions that allow you to perform typecasting. Here are some common typecasting functions:

# int(): Converts a value to an integer data type.
# float(): Converts a value to a floating-point data type.
# str(): Converts a value to a string data type.

from math import integer

# single value data typecasting
# example 1: Converting a string to an integer
num_str = "10"
num_int = int(num_str)  # Converts the string to an integer
print(num_int)  # Output: 10


print(float(30))##30.0
print(str(30))##'30'
print(int(30))##30
print(complex(30))##(30+0j)
print(bool(30))##True


# list
a=30
print(list(30))##type error
# tuple
print(tuple(30))##type error
# set
print(set(30))##type error
#dictionary
print(dict(30))##type error

#example 1: Converting a float to an integer
num_float = 3.14  
num_int = int(num_float)  # Converts the float to an integer
print(num_int)  # Output: 3

# multiple value data typecasting
#example 2: Converting an integer to a float  
num_int = 5
num_float = float(num_int)  # Converts the integer to a float
print(num_float)  # Output: 5.0

# list
num_list = [1, 2, 3, 4, 5]
num_tuple = tuple(num_list)  # Converts the list to a tuple
print(num_tuple)  # Output: (1, 2, 3, 4, 5)

# tuple
num_tuple = (1, 2, 3, 4, 5)
num_list = list(num_tuple)  # Converts the tuple to a list
print(num_list)  # Output: [1, 2, 3, 4, 5]

# set
num_set = {1, 2, 3, 4, 5}
num_list = list(num_set)  # Converts the set to a list
print(num_list)  # Output: [1, 2, 3, 4, 5]

#dictionary
num_dict = {'a': 1, 'b': 2, 'c': 3}
num_list = list(num_dict)  # Converts the dictionary keys to a list 
print(num_list)  # Output: ['a', 'b', 'c']