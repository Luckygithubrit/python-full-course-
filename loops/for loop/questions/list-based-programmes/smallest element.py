# Find the smallest element in a list.
n=[]
a=int(input("enter the number:"))

for i in range(a):
  b=int(input("enter the numbers:"))
  n.append(b)

small=9
for i in n:
  if(i<=small):
    small=i
print("small is:",small)
