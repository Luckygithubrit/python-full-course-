# Definition: An Armstrong number is a number whose sum of each digit raised to the power of the total number of digits is equal to the original number.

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


