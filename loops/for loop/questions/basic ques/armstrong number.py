a=int(input("enter a number:"))
same=a;
count=0;
sum=0
len=len(str(a))
for i in str(a):
  sum=sum+int(i)**len
if(sum==same):
  print("it is armstrong number");
else:
  print("it is not a armstrong number");


