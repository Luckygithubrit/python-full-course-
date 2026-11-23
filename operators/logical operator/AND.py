# AND Operator (and)

# Rule:
# - If Operand 1 is false, it returns Operand 1.
# - If Operand 1 is truth, it returns Operand 2.

# Examples using all data types
# 1. Integer (int)
print(1 and 2)       # 2
print(0 and 5)       # 0
print(10 and 20)     # 20
print(-5 and 10)     # 10



# 2. Float (float)
print(1.5 and 2.5)   # 2.5
print(0.0 and 5.5)   # 0.0
print(3.5 and 0.0)   # 0.0



# 3. Complex (complex)
print((2+3j) and (4+5j))  # (4+5j)
print(0j and (2+3j))      # 0j
print((2+3j) and 0j)      # 0j



# 4. Boolean (bool)
print(True and True)     # True
print(True and False)    # False
print(False and True)    # False



# 5. String (str)
print("Hello" and "Python")  # Python
print("" and "Python")       # Empty string
print("Hello" and "")        # Empty string



# 6. List (list)
print([1, 2] and [3, 4])  # [3, 4]
print([] and [1, 2])      # []
print([1, 2] and [])      # []



# 7. Tuple (tuple)
print((1, 2) and (3, 4))  # (3, 4)
print(() and (1, 2))      # ()
print((1, 2) and ())      # ()



# 8. Set (set)
print({1, 2} and {3, 4})  # {3, 4}
print(set() and {1, 2})   # set()
print({1, 2} and set())   # set()



# 9. Dictionary (dict)
print({"a": 1} and {"b": 2})  # {'b': 2}
print({} and {"a": 1})        # {}
print({"a": 1} and {})        # {}


