# Find common elements in two lists.# Find the largest element in a list.
n1=[]
n2=[]
a=int(input("enter the 1st list number:"))

for i in range(a):
  b=int(input("enter the numbers:"))
  n1.append(b)

a=int(input("enter the 2nd list number:"))

for i in range(a):
  b=int(input("enter the numbers:"))
  n2.append(b)


common=[]
for i in n1:
  if i in n2 and i not in common:
    common.append(i)
print("first list:",n1)
print("second list:",n2)
print("common elements are:",common) 
  

