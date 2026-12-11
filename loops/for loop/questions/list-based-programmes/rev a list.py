# Reverse a list using a for loop.

n=[]
a=int(input("enter the number:"))

for i in range(a):
  b=int(input("enter the numbers:"))
  n.append(b)

rev=[]
for i in range(len(n)-1,-1,-1):
  rev.append(n[i])
print("rev list is:",rev)



  

