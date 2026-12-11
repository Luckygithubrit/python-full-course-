# Check whether a string is palindrome.

a=input("enter string:")
rev=""
for i in a:
  rev=i+rev
if(rev==a):
  print("it is palindrome string")
else:
  print("it is not palindrome")