# Check whether a string is palindrome.

a=input("enter string:")
i=0
rev=""
while i<len(a):
  rev=a[i]+rev
  i+=1
if(rev==a):
  print("it is palindrome string")
else:
  print("it is not palindrome")
  
