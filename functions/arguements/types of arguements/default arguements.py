# Definition: Default arguments are arguments for which a default value is assigned to a parameter. If the caller does not provide a value, Python uses the default value.

def student(name, age=20):
    print("Name:", name)
    print("Age:", age)

student("Lucky")
student("John", 25)

# output

# Name: Lucky
# Age: 20

# Name: John
# Age: 25