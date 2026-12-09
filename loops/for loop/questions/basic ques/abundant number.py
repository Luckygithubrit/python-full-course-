# Write a Python program to check whether a given number is an Abundant Number. A number is called an Abundant Number if the sum of its proper divisors is greater than the original number.
# Input:
# Enter a number: 12
# Output:
# Factors = 1, 2, 3, 4, 6
# Sum = 1 + 2 + 3 + 4 + 6 = 16
# 16 > 12
# 12 is an Abundant Number

a=int(input("Enter a number:"))
sum=0
for i in range(1,a):
    if(a%i==0):
        sum=sum+i 
if(sum>a):
    print(a, "is an Abundant Number")
else:
    print(a, "is not an Abundant Number")

# using while loop:
# a=int(input("Enter a number:"))
# i=1
# sum=0
# while(i<a):
#     if(a%i==0):
#         sum=sum+i
#     i=i+1
# if(sum>a):
#     print(a, "is an Abundant Number")
# else:
#     print(a, "is not an Abundant Number")