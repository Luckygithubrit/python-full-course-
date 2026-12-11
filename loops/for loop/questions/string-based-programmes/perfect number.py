# Check whether a number is perfect.
# perfect number=whose factors sum is equal to its own number

a=int(input("enter the number"))
sum=0
for i in range(1,a):
  if(a%i==0):
    sum+=i
if(sum==a):
  print("it is perfect number")
else:
  print("not a perfect number")