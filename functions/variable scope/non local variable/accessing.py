# Accessing Non-Local Variable
def outer():
    a = 10

    def inner():
        print(a)

    inner()

outer()


# Output:
10


# Here, the inner function accesses the variable of the outer function.