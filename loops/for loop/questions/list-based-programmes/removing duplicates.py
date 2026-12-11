# Remove duplicates from a list.
n=[]
a=int(input("enter the number:"))

for i in range(a):
  b=int(input("enter the numbers:"))
  n.append(b)

new=[]
for i in n:
  if i not in new:
    new.append(i)
print("old list:",n)
print("after removing duplicates:",new)
