# . Instance Method
# Definition: An instance method is a method that works with instance (object) data. It takes self as its first parameter.

# Example:
class Student:
    def display(self):
        print("Hello Student")

s1 = Student()
s1.display()


# Output:
Hello Student


# Explanation:
# - class creates a class.
# - display() is an instance method.
# - self refers to the current object.
# - s1 is an object of the Student class.