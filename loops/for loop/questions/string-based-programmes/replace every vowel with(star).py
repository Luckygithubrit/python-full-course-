a=input("enter the string:")
temp=""
for i in a:
  if i.lower() in ('a','e','i','o','u'):
    temp=temp+"*"
  else:
    temp=temp+i
print(temp)
