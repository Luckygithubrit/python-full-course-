# Write a Python program to check whether a given number is a Harshad Number. A number is called a Harshad Number if it is completely divisible by the sum of its digits.
# Input:
# Enter a number: 18
# Output:
# Sum of digits = 1 + 8 = 9
# 18 % 9 = 0
# 18 is a Harshad Number

a=int(input("Enter a number:"))
temp=a
sum=0
while(temp>0):
    digit=temp%10
    sum=sum+digit
    temp=temp//10
if(a%sum==0):
    print(a, "is a Harshad Number")
else:
    print(a, "is not a Harshad Number") 