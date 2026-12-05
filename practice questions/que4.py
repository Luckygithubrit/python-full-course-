# Write a Python program to check whether a given number is a Neon Number. A number is called a Neon Number if the sum of the digits of its square is equal to the original number.
# Input:
# Enter a number: 9
# Output:
# Square = 9 * 9 = 81
# Sum of digits = 8 + 1 = 9
# 9 is a Neon Number

a=int(input("Enter a number:"))
square=a*a
sum=0
while(square>0):
    digit=square%10
    sum=sum+digit
    square=square//10
if(sum==a):
    print(a, "is a Neon Number")
else:
    print(a, "is not a Neon Number")