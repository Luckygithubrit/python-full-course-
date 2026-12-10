a=input("enter the string:")
b=a.split()
d={}
for i in b:
  if i in d:
    d[i]=d[i]+1
  else:
    d[i]=1
    
print(d)