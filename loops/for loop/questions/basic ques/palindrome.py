# reverse a number
a=int(input("Enter a number: "))
temp=a
reverse=0
for i in range(len(str(a))):
    digit=a%10
    reverse=reverse*10+digit
    a//=10
print("reverse of a number:",reverse)

if(reverse==temp):
  print("it is palindrome")
else:
  print("it is not palindrome")


# without using range function
a=int(input("Enter a number: "))
temp=str(a)
reverse=0
for i in str(a):
    digit=a%10
    reverse=reverse*10+digit
    a//=10
print("reverse of a number:",reverse)

if(reverse==temp):
  print("it is palindrome")
else:
  print("it is not palindrome")

# # # another approach
a=int(input("Enter a number: "))
temp=str(a)
reverse=""
for i in str(a):
    reverse=i+reverse
print("reverse of a number,reverse:",reverse)

if(reverse==temp):
  print("it is palindrome")
else:
  print("it is not palindrome")