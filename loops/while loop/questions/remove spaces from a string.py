print("enter the string:");
a=input("enter the word")
i=0
temp=""
while(i<len(a)):
  
  if a[i]!=" ":
    temp=temp+a[i]
  i+=1


print(temp)