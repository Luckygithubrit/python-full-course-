# Write a Python program to check whether a given number is an Automorphic Number. A number is called an Automorphic Number if its square ends with the same digits as the original number.
# Input:
# Enter a number: 25
# Output:
# Square = 25 * 25 = 625
# 625 ends with 25
# 25 is an Automorphic Number

# import operator


# a=int(input("Enter a number:"))
# square=str(a*a)

# if(str(square).endswith(str(a))):
#     print(a, "is an Automorphic Number")
# else:
#     print(a, "is not an Automorphic Number")
    

# # another way to check automorphic number is by using modulus operator
# a=int(input("Enter a number:"))
# square=a*a
# if(square%10**len(str(a))==a):
#     print(a, "is an Automorphic Number")  
# else:
#     print(a, "is not an Automorphic Number")


      
a = int(input("Enter a number: "))
square = str(a*a)
count = len(str(a))
lucky = True

for i in range(-count, 0):
    if square[i] != str(a)[i]:
        lucky= False
        break

if lucky:
    print(a, "is an Automorphic Number")
else:
    print(a, "is not an Automorphic Number")