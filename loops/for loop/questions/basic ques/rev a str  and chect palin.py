# write a programme to rev astring and check whether it is palindrome or not without using slicing

a=input("enter the string:")

rev=""
temp=a
for i in a:
    rev=i+rev
    
if(rev==temp):
  print("it is palindrome ")
else:
  print("it is not palindrome")
  

