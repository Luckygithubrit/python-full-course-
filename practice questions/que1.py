# Write a Python program to check whether a given number is a Deficient Number. A number is called a Deficient Number if the sum of its proper divisors is less than the original number.
# Input:
# Enter a number: 15
# Output:
# Factors = 1, 3, 5
# Sum = 1 + 3 + 5 = 9
# 9 < 15
# 15 is a Deficient Number

a=int(input("Enter a number:"))
sum=0
for i in range(1,a):
    if(a%i==0):
        sum=sum+i
if(sum<a):
    print(a, "is a Deficient Number")
else:
    print(a, "is not a Deficient Number")
    