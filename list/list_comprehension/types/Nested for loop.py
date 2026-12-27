# Type 4: Nested for loop
a = [1, 2]
b = [3, 4]

c = [i + j for i in a for j in b]

print(c)


# Output:
[4, 5, 5, 6]