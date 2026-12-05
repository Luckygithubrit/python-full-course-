
1. Introduction to Python
- Python is a high-level, interpreted, object-oriented programming language.
- Created by Guido van Rossum.
- Python is easy to learn and understand.
Example:
print("Hello World")



2. Variables
Variables are used to store data.
a = 10name = "Lucky"price = 99.5print(a)print(name)print(price)



3. Data Types
Data types define the type of data stored in a variable.
Data type	Example
int	a = 10
float	a = 10.5
complex	a = 2+3j
str	a = "Python"
bool	a = True
list	a = [10,20,30]
tuple	a = (10,20,30)
set	a = {10,20,30}
dict	a = {"name":"Lucky"}

Example:
a = 100print(type(a))



Output:
<class 'int'>


4. Type Casting
Converting one data type into another.
a = "100"b = int(a)print(b)



Other conversions:
int("10")float("10.5")str(100)list((1, 2, 3))tuple([1, 2, 3])



5. Input and Output
Output – print()
print("Hello Python")



Input – input()
name = input("Enter name: ")print(name)



Integer input:
a = int(input("Enter number: "))print(a)



6. Operators in Python
Operators perform operations on variables and values.
A. Arithmetic operators
Operator	Meaning	Example
+	Addition	10+5 = 15
-	Subtraction	10-5 = 5
*	Multiplication	10*5 = 50
/	Division	10/2 = 5.0
//	Floor division	10//3 = 3
%	Modulus	10%3 = 1
**	Power	2**3 = 8

B. Relational operators
Used to compare two values. Result is Boolean (True or False).
print(10 > 5)    # Trueprint(10 < 5)    # Falseprint(10 == 10)  # Trueprint(10 != 5)   # Trueprint(10 >= 10)  # Trueprint(5 <= 10)   # True



C. Logical operators
Three logical operators:
- and – Both conditions must be true.
- or – At least one condition must be true.
- not – Reverses the result.
print(10 > 5 and 20 > 10)  # Trueprint(10 > 5 or 20 < 10)   # Trueprint(not True)            # False



D. Assignment operators
a = 10a += 5print(a)  # 15a -= 2print(a)  # 13a *= 2print(a)  # 26



Other operators: =, +=, -=, *=, /=, //=, %=, **=.
E. Membership operators
Check whether a value exists in a sequence.
a = [10, 20, 30]print(20 in a)      # Trueprint(50 not in a)  # True



Operators: in, not in.
F. Identity operators
Check whether two variables refer to the same object.
a = [10, 20]b = ac = [10, 20]print(a is b)  # Trueprint(a is c)  # Falseprint(a == c)  # True



Operators: is, is not.
G. Bitwise operators
Work on binary representations of integers.
Operator	Meaning
&	AND
|	OR
^	XOR
~	NOT
>	Right shift

a = 5b = 3print(a & b)  # 1print(a | b)  # 7print(a ^ b)  # 6



7. Conditional Statements
Used to execute code based on conditions.
Simple if
a = 10if a > 5:    print("Greater")



if-else
a = 10if a % 2 == 0:    print("Even")else:    print("Odd")



if-elif-else
marks = 75if marks >= 90:    print("A Grade")elif marks >= 60:    print("B Grade")else:    print("C Grade")



8. Loops
Loops execute a block of code repeatedly.
For loop
for i in range(1, 6):    print(i)



Output: 1 2 3 4 5
While loop
i = 1while i <= 5:    print(i)    i += 1



Loop control statements
Statement	Meaning
break	Stops the loop
continue	Skips current iteration
pass	Does nothing

for i in range(1, 6):    if i == 3:        continue    print(i)



9. Strings
A string is a collection of characters enclosed in quotes.
a = "Python"print(a[0])      # Pprint(a[-1])     # nprint(a[0:3])    # Pytprint(len(a))    # 6



Important string methods
Method	Purpose
upper()	Converts to uppercase
lower()	Converts to lowercase
title()	Converts to title case
capitalize()	Capitalizes first character
strip()	Removes surrounding spaces
replace()	Replaces characters
split()	Splits string
find()	Finds position
count()	Counts occurrences
isalpha()	Checks alphabets
isdigit()	Checks digits
isnumeric()	Checks numeric characters
startswith()	Checks starting characters
endswith()	Checks ending characters

Example:
a = "python programming"print(a.upper())print(a.title())print(a.count("p"))print(a.replace("python", "Java"))



10. Lists
A list is an ordered, mutable collection. Duplicates are allowed.
a = [10, 20, 30, 40]print(a[0])a.append(50)a.remove(20)print(a)



List methods
Method	Purpose
append()	Adds one element
extend()	Adds multiple elements
insert()	Inserts an element
remove()	Removes specified value
pop()	Removes by index
sort()	Sorts elements
reverse()	Reverses list
index()	Returns index
count()	Counts elements
clear()	Removes all elements

11. Tuples
A tuple is ordered and immutable. Duplicates are allowed.
a = (10, 20, 30)print(a[0])print(len(a))print(a.count(20))



12. Sets
A set is an unordered collection of unique elements.
a = {10, 20, 30, 10}print(a)



Output: {10, 20, 30} (order may vary).
Set operations
a = {1, 2, 3}b = {3, 4, 5}print(a.union(b))print(a.intersection(b))print(a.difference(b))



13. Dictionaries
A dictionary stores data in key-value pairs.
student = {    "name": "Lucky",    "age": 22,    "course": "Python"}print(student["name"])print(student.get("age"))



Dictionary methods
- keys() – Returns keys.
- values() – Returns values.
- items() – Returns key-value pairs.
- update() – Updates dictionary.
- pop() – Removes a key.
- get() – Gets a value.
- clear() – Removes all items.
14. Functions
A function is a reusable block of code.
def add(a, b):    print(a + b)add(10, 20)



Types of functions:
1. Built-in functions – print(), len(), type().
2. User-defined functions – Created using def.
3. Lambda functions – Small anonymous functions.
Lambda example:
square = lambda x: x*xprint(square(5))



15. Comprehensions
A short way to create collections.
a = [i for i in range(1, 6)]print(a)



Output: [1, 2, 3, 4, 5]
16. Exception Handling
Used to handle runtime errors.
try:    a = 10 / 0except ZeroDivisionError:    print("Cannot divide by zero")finally:    print("Program completed")



Keywords: try, except, else, finally, raise.
17. Object-Oriented Programming (OOP)
OOP is a programming approach based on classes and objects.

Main concepts:
- Class
- Object
- Inheritance
- Polymorphism
- Encapsulation
- Abstraction
Example:
class Student:    def display(self):        print("Hello Student")s = Student()s.display()



18. File Handling
Used to read and write files.
f = open("demo.txt", "w")f.write("Hello Python")f.close()



Modes:
Mode	Meaning
r	Read
w	Write
a	Append
x	Create
b	Binary
t	Text

19. Important Built-in Functions
Function	Purpose
print()	Displays output
input()	Takes input
type()	Checks data type
len()	Returns length
range()	Generates sequence
max()	Maximum value
min()	Minimum value
sum()	Calculates total
abs()	Absolute value
round()	Rounds number
sorted()	Returns sorted list
enumerate()	Gives index and value
zip()	Combines iterables


20. Important Differences
Concept	Difference
List vs Tuple	List mutable; tuple immutable
List vs Set	List allows duplicates; set doesn't
== vs is	Value equality vs object identity
break vs continue	Stops loop vs skips iteration
remove() vs pop()	Removes value vs removes by index
/ vs //	Normal division vs floor division
append() vs extend()	Adds one item vs adds iterable elements

Python quick revision
Important points to remember
- Python uses indentation to define code blocks.
- Python is case-sensitive.
- Indexing starts from 0.
- Negative indexing starts from -1.
- Lists, sets and dictionaries are mutable.
- Strings and tuples are immutable.
- input() returns a string by default.
- range(1, 5) generates 1, 2, 3, 4.
- None represents the absence of a value.
