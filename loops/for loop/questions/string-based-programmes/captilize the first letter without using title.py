a=input("enter the string:")
temp=""
for i in range(len(a)):
  if(i==0):
    temp=temp+a[i].upper()
  else:
    temp+=a[i]
print(temp)