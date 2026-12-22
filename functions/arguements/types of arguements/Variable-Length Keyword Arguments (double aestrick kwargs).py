# Definition: Variable-length keyword arguments allow a function to accept any number of keyword arguments. Python stores these values in a dictionary.

# Example:
def student(**details):    
  print(details)
student(name="Lucky", age=22, city="Hyderabad", course="Python")


# Output:
# {
# 'name': 'Lucky',
# 'age': 22,
# 'city': 'Hyderabad',
# 'course': 'Python'
# }


# Explanation:
# - **details accepts multiple keyword arguments.
# - All values are stored in dictionary format.
# - Parameter names become dictionary keys.
# - Supplied values become dictionary values.