# B. Modifying Built-in Names

# Python built-in names can technically be reassigned, but it is not recommended because it can affect their normal usage.
print("Hello")

print = 100

print(print)


# Output:
Hello
TypeError


# Here, the built-in print() function is replaced by the integer 100, so it cannot be called as a function anymore.