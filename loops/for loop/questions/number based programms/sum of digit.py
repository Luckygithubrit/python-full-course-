# Find the sum of digits of a number.

# Count the number of digits in a number.
a=int(input("enter a number"))
sum=0
for i in str(a):
  sum=sum+int(i)
print("sum is:",sum)