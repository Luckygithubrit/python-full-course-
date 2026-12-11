# Find the second largest element.
n=[]
a=int(input("enter the number:"))

for i in range(a):
  b=int(input("enter the numbers:"))
  n.append(b)

first=n[0]
second=n[0]
for i in n:
  if(i>first):
    second=first
    
    first=i
  elif(i>second and i!=first):
    second=i
print("first is:",first)
print("second is :",second)
