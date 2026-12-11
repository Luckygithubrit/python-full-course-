# Find the frequency of each element.

n=[]
a=int(input("enter the number:"))

for i in range(a):
  b=int(input("enter the numbers:"))
  n.append(b)

d={}
for i in n:
  if i in d:
    d[i]=d[i]+1
  else:
    d[i]=1
    
print("list is:",n)
print ("frequenc:",d)



  

