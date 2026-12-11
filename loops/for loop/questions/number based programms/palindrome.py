# Check whether a number is palindrome.
a=input("enter a number")
rev=""
for i in range(len(a)-1,-1,-1):
  rev=rev+a[i]
if(rev==a):
  print(a," is palindrome")
else:
  print("no")