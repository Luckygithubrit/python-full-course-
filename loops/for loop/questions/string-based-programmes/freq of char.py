# Find the frequency of each character.
a=input("enter the string")
d={}
for i in a:
  if i in d:
    d[i]=d[i]+1
  else:
    d[i]=1
print(d)


# frequency of words
a=input("enter the string").split()
d={}
for i in a:
  if i in d:
    d[i]=d[i]+1
  else:
    d[i]=1
print(d)
