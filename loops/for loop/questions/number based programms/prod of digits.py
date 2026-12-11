# Find the product of digits of a number.
# Count the number of digits in a number.
a=int(input("enter a number"))
prod=1
for i in str(a):
  prod=prod*int(i)
print("prod of digits is:",prod)