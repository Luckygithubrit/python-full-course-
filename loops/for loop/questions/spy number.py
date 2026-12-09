a=int(input("enter a number"))
temp=str(a)
sum=0
prod=1
for i in str(a):
  rem=a%10
  sum=sum+rem
  prod=prod+rem
  a//=10
if(sum==prod):
  print("it is a spy number")
else:
  print("it is not a spy number")
  