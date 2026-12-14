# using count
a=input("enter the word")
temp=""
for i in a:
  
  if a.count(i)==1:
    print(i)
    
# without using count
a=input("enter the word")
temp=""
for i in a:
  c=0
  
  for j in a:
    if i==j:
      c+=1
if(c==1):
  print(i)