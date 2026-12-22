# Definition: Keyword-only arguments are arguments that must be passed using their parameter names. They cannot be supplied only by position.

# The * symbol is used to make parameters keyword-only.

# Example:
def student(name, *, age, city):    
    print("Name:", name)    
    print("Age:", age)    
    print("City:", city)
student("Lucky", age=22, city="Hyderabad")


# Output:
# Name: Lucky
# Age: 22
# City: Hyderabad