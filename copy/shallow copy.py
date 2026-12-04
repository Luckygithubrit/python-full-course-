# shallow copy means copies the address of source variable to destination variable. So, if we change the value of source variable then it will also change the value of destination variable.

# example 1: Copying a list using shallow copy
list1 = [1, 2, 3, 4, 5]
list2 = list1.copy()  # This is a shallow copy
list1[0] = 10  # Changing the value of list1
print(list2)  # Output: [1, 2, 3, 4, 5] - list2 is not changed