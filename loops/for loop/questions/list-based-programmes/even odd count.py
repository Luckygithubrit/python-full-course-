#  Count even and odd numbers in a list.

n=[]
a=int(input("enter the number:"))

for i in range(a):
  b=int(input("enter the numbers:"))
  n.append(b)

even=0
odd=0
for i in n:
  if(i%2==0):
    even+=1
  elif(i%2!=0):
    odd+=1
print("even count is:",even)
print("odd count:",odd)
