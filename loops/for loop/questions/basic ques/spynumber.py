# sum of a number=product sum
# 1124
# 1+1+2+4=8
# 1*1*2*4=8

a=int(input("enter a number"))
temp=a
sum=0
prod=1
for i in str(a):
  rem=int(i)
  sum=sum+rem
  prod=prod*rem
  a//=10
if(sum==prod):
  print("it is a spy number")
else:
  print("it is not a spy number")
  
  
