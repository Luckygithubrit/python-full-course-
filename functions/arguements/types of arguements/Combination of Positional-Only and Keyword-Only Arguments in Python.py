# Python allows us to combine positional-only and keyword-only parameters in a single function.
# 1. Syntax

def function_name(a, b, /, c, d, *, e, f):    
  statements


# Explanation:
# - a, b → Positional-only parameters.
# - / → Indicates the end of positional-only parameters.
# - c, d → Can be passed positionally or by keyword.
# - * → Indicates the beginning of keyword-only parameters.
# - e, f → Keyword-only parameters.
# 2. Example
def student(name, age, /, city, *, course, college):    
  print("Name:", name)    
  print("Age:", age)    
  print("City:", city)    
  print("Course:", course)    
  print("College:", college)
  student("Lucky", 22, "Hyderabad",course="Python", college="LPU")


# Output:
# Name: Lucky
# Age: 22
# City: Hyderabad
# Course: Python
# College: LPU

# Rules
# 1. / separates positional-only parameters from the remaining parameters.
# 2. * separates positional-or-keyword parameters from keyword-only parameters.
# 3. Positional-only parameters cannot be passed using parameter names.
# 4. Keyword-only parameters must be passed using parameter names.
# 5. Normal parameters between / and * can be passed either way.
# 5. Incorrect Examples
# Incorrect positional-only usage:
# student(name="Lucky", 22, "Hyderabad",        course="Python", college="LPU")


# Incorrect keyword-only usage:
# student("Lucky", 22, "Hyderabad", "Python", "LPU")


# Both produce a TypeError.
# Remember
# - / = Positional-only.
# - * = Keyword-only.
# - Between / and * = Positional or keyword.



