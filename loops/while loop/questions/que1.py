# 1.Write a Python program to find the sum of all even digits in a given number.

a=int(input("Enter a number:"))
sum=0;
while(a>0):
    digit=a%10
    if(digit%2==0):
        sum=sum+digit
    a=a//10
print("Sum of all even digits:", sum)