# Check whether a number is Armstrong.


a=int(input("enter a number:"))
temp=a
# count=0
sum=0
len=len(str(a))
for i in str(a):
  sum=sum+int(i)**len
if(sum==temp):
  print("it is armstrng number")
else:
  print("it is not armstrong njumner")