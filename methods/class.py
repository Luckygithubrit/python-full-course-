# Class Method
# Definition: A class method works with class-level data. It takes cls as its first parameter and uses the @classmethod decorator.

# Example:
class Student:
    college = "LPU"

    @classmethod
    def display(cls):
        print(cls.college)

Student.display()


# Output:
LPU


# Explanation:
# - @classmethod converts the method into a class method.
# - cls refers to the class itself.
# - It can access and modify class-level attributes.
