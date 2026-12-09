# Write a Python program to check whether a given number is a Duck Number. A number is called a Duck Number if it contains at least one zero, excluding leading zeros.
# Input:
# Enter a number: 1025
# Output:
# Digits = 1, 0, 2, 5
# Zero is present
# 1025 is a Duck Number
a=int(input("Enter a number:"))
zero=False
while(a>0):
    digit=a%10
    if(digit==0):
        zero=True
    a=a//10
if(zero):
    print(a, "is a Duck Number")
else:
    print(a, "is not a Duck Number")
