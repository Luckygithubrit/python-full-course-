# deep copy means creating a new object and recursively copying all objects found in the original. Changes made to the original object do not affect the deep copied object.

# example 1: Copying a list using deep copy
import copy
list1 = [1, 2, 3, 4, 5]
list2 = copy.deepcopy(list1)  # This is a deep copy
list1[0] = 10  # Changing the value of list1
print(list2)  # Output: [1, 2, 3, 4, 5] - list2 is not changed
