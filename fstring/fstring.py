# fstring is a way to format strings in Python. It allows you to embed expressions inside string literals, using curly braces {}. The expressions are evaluated at runtime and then formatted using the format() protocol.

# fstring is available in Python 3.6 and later versions.
name = "Alice"
age = 30
# Using fstring to format a string
message = f"Hello, my name is {name} and I am {age} years old."
print(message)  # Output: Hello, my name is Alice and I am 30 years old.

# ex2 
height = 5.8
message2 = f"Hello, my name is {name} and I am {age} years old. I am {height} feet tall."
print(message2)  # Output: Hello, my name is Alice and I am 30 years old. I am 5.8 feet tall.
