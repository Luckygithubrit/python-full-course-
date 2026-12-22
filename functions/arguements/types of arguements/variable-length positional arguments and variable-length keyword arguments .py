# we can combine variable-length positional arguments (*args) and variable-length keyword arguments (**kwargs) in a single function.
# 1. Example
def student(*args, **kwargs):    
  print("Positional arguments:", args)    
  print("Keyword arguments:", kwargs)
  student("Lucky", 22, "Python", city="Hyderabad", college="LPU")


# Output:
# Positional arguments: ('Lucky', 22, 'Python')
# Keyword arguments: {'city': 'Hyderabad', 'college': 'LPU'}


# 2. Explanation
# - *args collects multiple positional arguments into a tuple.
# - **kwargs collects multiple keyword arguments into a dictionary.
# - You can pass any number of positional and keyword arguments.
# 3. Combination with normal arguments
def employee(name, *args, **kwargs):    
  print("Name:", name)    
  print("Other details:", args)    
  print("Additional information:", kwargs)
  employee("Lucky", 22, "Developer", city="Hyderabad", salary=25000)


# Output:
# Name: Lucky
# Other details: (22, 'Developer')
# Additional information: {'city': 'Hyderabad', 'salary': 25000}


# 4. Important order
# When defining a function, the order is:
def example(normal, *args, keyword_only=None, **kwargs):   
  pass


# 1. Normal parameters
# 2. *args
# 3. Keyword-only parameters (if any)
# 4. **kwargs