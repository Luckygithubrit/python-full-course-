                                                  --------PYTHON NOTES-------

Python Full Notes with Examples
A complete beginner-to-intermediate reference. Every topic has a short explanation and runnable code.
1. Introduction and Setup
Python is a high-level, interpreted, dynamically typed, general-purpose language. It is known for readable syntax and a huge library ecosystem (web, data science, automation, AI).
print("Hello, World!")   # your first program
Run a file with python file.py. Use python alone for the interactive shell (REPL). Check the version with python --version.
Key facts:
• Indentation (4 spaces) defines blocks, not braces.
• # starts a comment; triple quotes """ """ make docstrings or multi-line strings.
• Everything is an object.
2. Variables and Data Types
Variables are names bound to objects. No type declaration is needed.
name = "Asha"        # str
age = 21             # int
height = 5.6         # float
is_student = True    # bool
nothing = None       # NoneType
z = 3 + 4j           # complex

print(type(age))     # <class 'int'>

# multiple assignment
a, b, c = 1, 2, 3
x = y = 0
a, b = b, a         # swap
Naming rules: letters, digits, underscore; cannot start with a digit; case-sensitive; avoid keywords like if, class. Convention: snake_case for variables and functions, CamelCase for classes, UPPER_CASE for constants.
Type conversion
int("42")        # 42
float("3.14")    # 3.14
str(100)         # '100'
bool(0)          # False (0, '', [], {}, None are falsy)
list("abc")      # ['a', 'b', 'c']
Input and output
name = input("Enter your name: ")   # always returns a string
n = int(input("Enter a number: "))
print("Hi", name, sep="-", end="!\n")
print(f"{name} is {n} years old")     # f-string
3. Operators
# Arithmetic
7 + 2, 7 - 2, 7 * 2     # 9, 5, 14
7 / 2                   # 3.5   (true division)
7 // 2                  # 3     (floor division)
7 % 2                   # 1     (modulus)
2 ** 10                 # 1024  (power)

# Comparison: ==  !=  >  <  >=  <=
# Logical:    and  or  not
# Identity:   is  is not     (same object?)
# Membership: in  not in
# Bitwise:    &  |  ^  ~  <<  >>

x = 5
x += 3      # x = x + 3 -> 8
print(1 < x < 10)   # chained comparison: True
4. Strings
Strings are immutable sequences of characters.
s = "Python Programming"

s[0]          # 'P'
s[-1]         # 'g'
s[0:6]        # 'Python'   (slicing start:stop:step)
s[::-1]       # reversed
len(s)        # 18

s.upper()  ; s.lower() ; s.title()
s.strip()                 # remove surrounding whitespace
s.replace("Python", "Java")
s.split(" ")              # ['Python', 'Programming']
",".join(["a", "b"])      # 'a,b'
s.startswith("Py")  ; s.endswith("ing")
s.find("gram")            # index or -1
s.count("m")
"abc".isalpha() ; "123".isdigit()
Formatting
name, pi = "Ravi", 3.14159
print(f"{name} {pi:.2f}")            # Ravi 3.14
print("{} scored {}".format(name, 90))
print("%s is %d" % (name, 20))
print(f"{1000000:,}")                # 1,000,000
print(f"{name:>10}|{name:<10}|{name:^10}")   # align
Escape characters: \n newline, \t tab, \\ backslash. Raw string: r"C:\new\folder".
5. Control Flow
marks = 72

if marks >= 90:
    grade = "A"
elif marks >= 60:
    grade = "B"
else:
    grade = "C"

# ternary
result = "pass" if marks >= 35 else "fail"
match-case (Python 3.10+)
command = "stop"
match command:
    case "go":
        print("Going")
    case "stop" | "halt":
        print("Stopping")
    case _:
        print("Unknown")
6. Loops
# for loop over a sequence
for ch in "hi":
    print(ch)

for i in range(5):          # 0..4
    print(i)
for i in range(2, 10, 3):   # 2, 5, 8
    print(i)

# while loop
n = 3
while n > 0:
    print(n)
    n -= 1

# break, continue, else
for i in range(10):
    if i == 3:
        continue        # skip this iteration
    if i == 6:
        break           # exit loop
    print(i)
else:
    print("runs only if loop was not broken")

# enumerate and zip
fruits = ["apple", "mango"]
for idx, f in enumerate(fruits, start=1):
    print(idx, f)
for f, p in zip(fruits, [100, 80]):
    print(f, p)
Pattern example
for i in range(1, 5):
    print("*" * i)
7. Lists
Ordered, mutable, allow duplicates.
nums = [5, 2, 9, 1]

nums.append(7)          # add at end
nums.insert(0, 100)     # add at index
nums.extend([3, 4])     # add many
nums.remove(9)          # remove by value
nums.pop()              # remove last (or pop(i))
nums.sort()             # in place; reverse=True for descending
nums.reverse()
sorted(nums)            # returns a new list
len(nums), min(nums), max(nums), sum(nums)
nums.index(5) ; nums.count(2)

nums[1:3]               # slicing
nums[::-1]              # reversed copy

# copying
b = nums.copy()         # shallow copy (b = nums only aliases!)

# nested list
matrix = [[1, 2], [3, 4]]
print(matrix[1][0])     # 3
8. Tuples
Ordered and immutable.
t = (1, 2, 3)
single = (5,)          # note the comma
x, y, z = t            # unpacking
first, *rest = t       # first=1, rest=[2, 3]
t.count(2) ; t.index(3)
Use tuples for fixed data (coordinates, records) and as dictionary keys.
9. Sets
Unordered collection of unique, hashable items.
s = {1, 2, 3, 3}        # {1, 2, 3}
empty = set()           # {} would create a dict
s.add(4) ; s.discard(10) ; s.remove(1)

a, b = {1, 2, 3}, {3, 4}
a | b       # union        {1, 2, 3, 4}
a & b       # intersection {3}
a - b       # difference   {1, 2}
a ^ b       # symmetric difference

unique = list(set([1, 1, 2, 2, 3]))   # remove duplicates
10. Dictionaries
Key-value pairs; insertion-ordered; keys must be hashable.
student = {"name": "Asha", "age": 20}

student["city"] = "Hyderabad"        # add / update
student.get("phone", "N/A")          # safe access with default
del student["age"]
student.pop("city")

student.keys() ; student.values() ; student.items()
for k, v in student.items():
    print(k, v)

student.update({"age": 21})
"name" in student                    # True (checks keys)

# counting words
from collections import Counter
print(Counter("banana"))   # Counter({'a': 3, 'n': 2, 'b': 1})

# merge (3.9+)
merged = {"a": 1} | {"b": 2}
11. Comprehensions
Compact ways to build collections.
squares = [x**2 for x in range(6)]                 # [0, 1, 4, 9, 16, 25]
evens = [x for x in range(10) if x % 2 == 0]
labels = ["even" if x % 2 == 0 else "odd" for x in range(4)]

sq_dict = {x: x**2 for x in range(4)}              # {0: 0, 1: 1, 2: 4, 3: 9}
unique_len = {len(w) for w in ["hi", "to", "cat"]} # {2, 3}
gen = (x * 2 for x in range(5))                    # generator expression

flat = [n for row in [[1, 2], [3, 4]] for n in row]  # [1, 2, 3, 4]
12. Functions
def greet(name, greeting="Hello"):
    """Return a greeting string."""
    return f"{greeting}, {name}!"

print(greet("Ravi"))
print(greet(greeting="Hi", name="Asha"))   # keyword arguments
Argument types
def total(*args):            # any number of positional args -> tuple
    return sum(args)

def show(**kwargs):          # any number of keyword args -> dict
    for k, v in kwargs.items():
        print(k, v)

def f(a, b, /, c, *, d):     # a,b positional-only; d keyword-only
    return a + b + c + d

total(1, 2, 3)              # 6
show(x=1, y=2)
nums = [1, 2, 3]
total(*nums)                # unpack a list into arguments
Multiple return values
def min_max(lst):
    return min(lst), max(lst)   # returns a tuple

lo, hi = min_max([4, 1, 9])
Lambda, map, filter, reduce
square = lambda x: x * x
list(map(square, [1, 2, 3]))            # [1, 4, 9]
list(filter(lambda x: x > 1, [1, 2, 3])) # [2, 3]

from functools import reduce
reduce(lambda a, b: a + b, [1, 2, 3, 4])  # 10

sorted(["bb", "a", "ccc"], key=len)       # sort by length
Scope (LEGB: Local, Enclosing, Global, Built-in)
count = 0
def inc():
    global count      # modify a global
    count += 1

def outer():
    x = 1
    def inner():
        nonlocal x    # modify enclosing variable
        x += 1
    inner()
    return x
Recursion
def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)

print(factorial(5))   # 120
Mutable default argument trap
def bad(item, bucket=[]):      # same list reused across calls!
    bucket.append(item)
    return bucket

def good(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket
13. Modules and Packages
A module is a .py file; a package is a folder of modules (with __init__.py).
import math
from math import sqrt, pi
import random as rnd

print(math.floor(3.7), sqrt(16), pi)
print(rnd.randint(1, 10), rnd.choice(["a", "b"]))

# your own module: mymodule.py
# def hello(): print("hi")
# import mymodule; mymodule.hello()

if __name__ == "__main__":
    print("runs only when executed directly, not when imported")
Install third-party packages with pip install requests.
14. File Handling
# write (overwrites) / append
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("line 1\n")
    f.writelines(["line 2\n", "line 3\n"])

with open("notes.txt", "a") as f:
    f.write("appended\n")

# read
with open("notes.txt") as f:
    whole = f.read()          # entire file

with open("notes.txt") as f:
    for line in f:            # memory-efficient line by line
        print(line.strip())
Modes: r read, w write, a append, x create, b binary, + read/write.
JSON and CSV
import json, csv

data = {"name": "Asha", "marks": [90, 80]}
with open("d.json", "w") as f:
    json.dump(data, f, indent=2)
with open("d.json") as f:
    loaded = json.load(f)

with open("s.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["name", "marks"])
    w.writerow(["Asha", 90])
pathlib
from pathlib import Path
p = Path("folder") / "file.txt"
p.exists() ; p.suffix ; p.parent
p.read_text() ; p.write_text("hello")
15. Exception Handling
try:
    n = int(input("Number: "))
    print(10 / n)
except ValueError:
    print("Not a number")
except ZeroDivisionError:
    print("Cannot divide by zero")
except Exception as e:
    print("Other error:", e)
else:
    print("No error occurred")
finally:
    print("Always runs")

# raising
def set_age(a):
    if a < 0:
        raise ValueError("Age cannot be negative")

# custom exception
class InsufficientFunds(Exception):
    pass
Common exceptions: ValueError, TypeError, KeyError, IndexError, FileNotFoundError, ZeroDivisionError, AttributeError, ImportError.
16. Object-Oriented Programming
class Account:
    bank = "SBI"                      # class attribute

    def __init__(self, owner, balance=0):
        self.owner = owner            # instance attributes
        self._balance = balance       # _ = "protected" by convention

    def deposit(self, amt):
        self._balance += amt

    def __str__(self):                # readable string
        return f"{self.owner}: {self._balance}"

    def __repr__(self):               # debugging string
        return f"Account({self.owner!r}, {self._balance})"

    @property
    def balance(self):                # getter
        return self._balance

    @classmethod
    def from_string(cls, s):          # alternative constructor
        name, bal = s.split(",")
        return cls(name, int(bal))

    @staticmethod
    def is_valid(amount):             # no self / cls
        return amount > 0

acc = Account("Asha", 500)
acc.deposit(250)
print(acc, acc.balance)
Inheritance and polymorphism
class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        return "..."

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)        # call parent constructor
        self.breed = breed
    def speak(self):                  # method overriding
        return "Woof"

class Cat(Animal):
    def speak(self):
        return "Meow"

for a in [Dog("Rex", "Lab"), Cat("Tom")]:
    print(a.name, a.speak())          # polymorphism

isinstance(Dog("R", "L"), Animal)     # True
Magic (dunder) methods
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def __add__(self, o):
        return Vector(self.x + o.x, self.y + o.y)
    def __eq__(self, o):
        return (self.x, self.y) == (o.x, o.y)
    def __len__(self):
        return 2

print((Vector(1, 2) + Vector(3, 4)).x)   # 4
Four pillars: encapsulation, abstraction, inheritance, polymorphism.
Abstract classes and dataclasses
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self): ...

class Square(Shape):
    def __init__(self, s): self.s = s
    def area(self): return self.s ** 2

from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int = 0

print(Point(3))   # Point(x=3, y=0)
17. Iterators and Generators
# iterator protocol
it = iter([1, 2, 3])
print(next(it), next(it))     # 1 2

# generator: uses yield, produces values lazily
def countdown(n):
    while n > 0:
        yield n
        n -= 1

for v in countdown(3):
    print(v)                  # 3 2 1

def fib():
    a, b = 0, 1
    while True:               # infinite sequence, no memory cost
        yield a
        a, b = b, a + b

from itertools import islice
print(list(islice(fib(), 8)))  # [0, 1, 1, 2, 3, 5, 8, 13]
18. Decorators
A decorator wraps a function to add behavior.
import time
from functools import wraps

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {time.time() - start:.4f}s")
        return result
    return wrapper

@timer
def slow(n):
    return sum(range(n))

slow(1_000_000)
19. Context Managers
class Timer:
    def __enter__(self):
        print("start")
        return self
    def __exit__(self, exc_type, exc, tb):
        print("end")

with Timer():
    print("working")

# shortcut with contextlib
from contextlib import contextmanager

@contextmanager
def tag(name):
    print(f"<{name}>")
    yield
    print(f"</{name}>")
20. Useful Standard Library
import datetime, os, sys, collections, itertools

now = datetime.datetime.now()
print(now.strftime("%d-%m-%Y %H:%M"))

from collections import defaultdict, deque, namedtuple
groups = defaultdict(list)
groups["a"].append(1)            # no KeyError

q = deque([1, 2, 3])
q.appendleft(0) ; q.pop()        # fast at both ends

Point = namedtuple("Point", "x y")
p = Point(1, 2) ; print(p.x)

from itertools import permutations, combinations, product
list(combinations([1, 2, 3], 2))  # [(1,2), (1,3), (2,3)]

os.listdir(".") ; os.getcwd()
sys.argv                          # command-line arguments
21. Regular Expressions
import re

text = "Call 9876543210 or 9123456780"
re.findall(r"\d{10}", text)           # ['9876543210', '9123456780']
re.search(r"(\d{3})\d+", text).group(1)
re.sub(r"\d", "#", "a1b2")            # 'a#b#'
re.match(r"^[\w.]+@\w+\.\w+$", "me@site.com")   # simple email check
Common tokens: \d digit, \w word char, \s space, . any, * 0+, + 1+, ? optional, {n} exactly n, ^ start, $ end, [] set, () group.
22. Type Hints
Hints do not enforce types at runtime but help editors and tools such as mypy.
def area(w: float, h: float) -> float:
    return w * h

names: list[str] = ["a", "b"]
ages: dict[str, int] = {"x": 1}
maybe: int | None = None          # Python 3.10+
23. Virtual Environments and pip
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install requests pandas
pip freeze > requirements.txt
pip install -r requirements.txt
deactivate
24. Concurrency in Brief
# threads: good for I/O-bound work
from concurrent.futures import ThreadPoolExecutor
def work(n): return n * 2
with ThreadPoolExecutor(4) as ex:
    print(list(ex.map(work, range(5))))

# processes: CPU-bound work (bypasses the GIL)
# from concurrent.futures import ProcessPoolExecutor

# asyncio: many concurrent I/O tasks, single thread
import asyncio
async def hello():
    await asyncio.sleep(1)
    return "done"
print(asyncio.run(hello()))
25. Popular Libraries
• NumPy: fast arrays and math
• pandas: tables and data analysis
• matplotlib / seaborn: plotting
• requests: HTTP calls
• Flask / Django / FastAPI: web development
• scikit-learn, TensorFlow, PyTorch: machine learning
• BeautifulSoup / Selenium: scraping and automation
• pytest: testing
26. Practice Programs
# 1. Prime check
def is_prime(n):
    if n < 2: return False
    return all(n % i for i in range(2, int(n**0.5) + 1))

# 2. Palindrome
def is_pal(s):
    s = s.lower()
    return s == s[::-1]

# 3. Fibonacci list
def fib_list(n):
    a, b, out = 0, 1, []
    for _ in range(n):
        out.append(a); a, b = b, a + b
    return out

# 4. Word frequency
def word_freq(text):
    freq = {}
    for w in text.lower().split():
        freq[w] = freq.get(w, 0) + 1
    return freq

# 5. FizzBuzz
for i in range(1, 16):
    print("FizzBuzz" if i % 15 == 0 else "Fizz" if i % 3 == 0 else "Buzz" if i % 5 == 0 else i)
27. Quick Cheat Sheet
Type
Ordered
Mutable
Duplicates
Syntax
list
Yes
Yes
Yes
[1, 2]
tuple
Yes
No
Yes
(1, 2)
set
No
Yes
No
{1, 2}
dict
Yes (by insertion)
Yes
Unique keys
{"a": 1}
