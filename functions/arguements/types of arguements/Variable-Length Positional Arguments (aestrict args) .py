# Definition: Variable-length positional arguments allow a function to accept any number of positional arguments. Python stores these values in a tuple.

def add(*a):
    total = 0

    for i in a:
        total = total + i

    print(total)

add(10, 20, 30, 40)

# Output:
# 100


# Explanation:
# - *a accepts multiple positional arguments.
# - The values are stored in a tuple: (10, 20, 30, 40).
# - The for loop accesses each value.
# - All values are added together.