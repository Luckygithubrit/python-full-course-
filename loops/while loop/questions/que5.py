# 5. Write a Python program to find the smallest digit in a given number.
a=int(input("Enter a number:"))
smallest=9
while(a>0):
    digit=a%10
    if(digit<smallest):
        smallest=digit
    a=a//10
print("Smallest digit:", smallest)
