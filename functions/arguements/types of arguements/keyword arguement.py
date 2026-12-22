# Definition: Keyword arguments are passed by specifying the parameter name along with its value. The order of arguments does not matter.

def student(name, age, city):
    print("Name:", name)
    print("Age:", age)
    print("City:", city)

student(age=22, city="Hyderabad", name="Lucky")

# output

# Name: Lucky
# Age: 22
# City: Hyderabad