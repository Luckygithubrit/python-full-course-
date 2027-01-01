# 3. Static Method
# Definition: A static method is a method that does not require self or cls. It is used for operations related to a class but does not depend on instance or class data.

# Example:
class Student:
    @staticmethod
    def display():
        print("Welcome to Python")

Student.display()


# Output:
Welcome to Python


# Explanation:
# - @staticmethod is used to define a static method.
# - It does not take self or cls automatically.
# - It can be called using the class name or an object.
