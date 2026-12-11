# Find the largest element in a list.
n=[]
a=int(input("enter the number:"))

for i in range(a):
  b=int(input("enter the numbers:"))
  n.append(b)

large=0
for i in n:
  if(i>=large):
    large=i
print("large is:",large)



  

