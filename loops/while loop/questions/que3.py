# 3. Write a Python program to count the number of digits in a given number.

a=int(input("Enter a number:"))
count=0
while(a>0):
    count=count+1
    a=a//10 
print("Number of digits:", count) 