a=input("enter the string:").split()
i=0
d={}
while(i<len(a)):
  if a[i] in d:
    d[a[i]]=d[a[i]]+1
    
  else:
    d[a[i]]=1
    i+=1
print(d)
