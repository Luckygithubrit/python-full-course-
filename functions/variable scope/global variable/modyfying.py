# Modifying Global Variable

# To modify a global variable inside a function, we use the global keyword.
a = 10

def display():
    global a
    a = 20

display()
print(a)


# Output:
20


# Here, the global variable value changes from 10 to 20.