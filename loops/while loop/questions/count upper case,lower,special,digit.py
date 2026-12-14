a=input("enter the string:")
vowels=0
conso=0
digit=0
special=0
i=0
while(i<len(a)):
  if a[i].lower() in ('a','e','i','o','u'):
    vowels=vowels+1
  elif a[i].isalpha():
    conso=conso+1
  elif a[i].isdigit():
    digit+=1
  elif a[i]!=" ":
    special+=1
  i+=1
print("vowels are:",vowels)
print("conso are:",conso)
print("digit are:",digit)
print("special characer:",special)