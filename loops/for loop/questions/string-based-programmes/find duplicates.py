
a=input("enter the word")
temp=""
for i in a:
  
  if i in temp:
    print(i)
  else:
    temp+=i
  


print(i)

# approach 2

a=input("enter the word")
temp=""
dup=""
for i in a:
  
  if i in temp and i not in dup:
    dup+=i
  else:
    temp+=i
print(dup)