# Syntax:
# new_list = [value_if_true if condition else value_if_false for variable in iterable]


# Example: Replace odd numbers with zero.
a = [1, 2, 3, 4, 5]

b = [i if i % 2 == 0 else 0 for i in a]

print(b)


# Output:
[0, 2, 0, 4, 0]


