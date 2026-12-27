# Without List Comprehension
# 
# Using a normal for loop:
a = [1, 2, 3, 4, 5]
b = []

for i in a:
    b.append(i * 2)

print(b)


# Output:
[2, 4, 6, 8, 10]


# Using list comprehension:
a = [1, 2, 3, 4, 5]

b = [i * 2 for i in a]

print(b)


# Output:
[2, 4, 6, 8, 10]