# Count positive and negative numbers.

n=[]
a=int(input("enter the number:"))

for i in range(a):
  b=int(input("enter the numbers:"))
  n.append(b)

positive=0
negative=0
for i in n:
  if(i>=0):
    positive+=1
  elif(i<0):
    negative=+1
print("positive count:",positive)
print("negative count:",negative)



  

