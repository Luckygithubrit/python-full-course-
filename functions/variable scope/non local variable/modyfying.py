# Modifying Non-Local Variable

# To modify the outer function variable inside the inner function, we use the nonlocal keyword.
def outer():
    a = 10

    def inner():
        nonlocal a
        a = 20

    inner()
    print(a)

outer()


# Output:
20


# Here, the value of a changes from 10 to 20.