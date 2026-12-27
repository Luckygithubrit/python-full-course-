# Syntax:
# new_list = [expression for variable in iterable if condition]


# Example: Get even numbers.
a = [1, 2, 3, 4, 5, 6]

b = [i for i in a if i % 2 == 0]

print(b)


# Output:
[2, 4, 6]