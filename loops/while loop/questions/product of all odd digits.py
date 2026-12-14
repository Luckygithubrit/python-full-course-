# 2. Write a Python program to find the product of all odd digits in a given number.

a=int(input("Enter a number:"))
product=1
while(a>0):
    digit=a%10
    if(digit%2!=0):
        product=product*digit
    a=a//10
print("Product of all odd digits:", product)