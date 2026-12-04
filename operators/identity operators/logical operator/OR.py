# OR Operator (or)

# Rule:
# - If Operand 1 is truth, it returns Operand 1.
# - If Operand 1 is false, it returns Operand 2.

# Examples using all data types
# 1. Integer
print(1 or 2)      # 1
print(0 or 5)      # 5
print(0 or 0)      # 0



# 2. Float
print(1.5 or 2.5)  # 1.5
print(0.0 or 5.5)  # 5.5



# 3. Complex
print((2+3j) or (4+5j))  # (2+3j)
print(0j or (2+3j))      # (2+3j)



# 4. Boolean
print(True or False)   # True
print(False or True)   # True
print(False or False)  # False



# 5. String
print("Hello" or "Python")  # Hello
print("" or "Python")       # Python
print("" or "")             # Empty string



# 6. List
print([1, 2] or [3, 4])  # [1, 2]
print([] or [1, 2])      # [1, 2]
print([] or [])          # []



# 7. Tuple
print((1, 2) or (3, 4))  # (1, 2)
print(() or (1, 2))      # (1, 2)
print(() or ())          # ()



# 8. Set
print({1, 2} or {3, 4})  # {1, 2}
print(set() or {1, 2})   # {1, 2}



# 9. Dictionary
print({"a": 1} or {"b": 2})  # {'a': 1}
print({} or {"a": 1})        # {'a': 1}



