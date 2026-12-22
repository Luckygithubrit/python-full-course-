# Definition: Positional-only arguments are arguments that must be passed according to their position. They cannot be passed using keyword names.

# The / symbol is used to specify positional-only parameters.

# Example:

def student(name, age, /):    
  print("Name:", name)    
  print("Age:", age)
  student("Lucky", 22)


# Output:
# Name: Lucky
# Age: 22


# Explanation:
# - name and age are positional-only parameters.
# - / indicates that these parameters must be supplied by position.
# - They cannot be passed using keyword names.
# Incorrect example:
# student(name="Lucky", age=22)


# This raises a TypeError because the parameters are positional-only.