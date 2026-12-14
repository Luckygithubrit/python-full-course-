a=input("enter the string")
d={}
for i in a:
  if i in d:
    d[i]=d[i]+1
  else:
    d[i]=1
print(d)
value=sorted(d.values(),reverse=True)
second=value[1]
for i in d:
  if d[i]==second:
    
    print("second freq",i)
    print("frequency:",second)
    break;