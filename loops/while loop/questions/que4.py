# 4. Write a Python program to find the largest digit in a given number.

a=int(input("Enter a number:"))
largest=0
while(a>0):
    digit=a%10
    if(digit>largest):
        largest=digit
    a=a//10
print("Largest digit:", largest)
