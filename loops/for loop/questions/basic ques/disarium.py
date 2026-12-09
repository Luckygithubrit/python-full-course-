# Write a Python program to check whether a given number is a Disarium Number. A number is called a Disarium Number if the sum of its digits raised to their respective positions (from left to right) is equal to the original number.
# Input:
# Enter a number: 135
# Output:
# 1^1 + 3^2 + 5^3
# = 1 + 9 + 125
# = 135
# 135 is a Disarium Number

a=int(input("Enter a number:"))
temp=str(a)
count=1
sum=0
for i in str(temp):
    digit=int(i)
    sum=sum+digit**count
    count=count+1
    temp=a//10
if(sum==a):
    print(a, "is a Disarium Number")  
    
else:
    print(a, "is not a Disarium Number")
    
