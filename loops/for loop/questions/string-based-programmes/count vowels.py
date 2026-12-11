# Count vowels in a string
a=input("enter the string:")
vowels=0
conso=0
for i in a:
  if i.lower() in ('a','e','i','o','u'):
    vowels=vowels+1
  elif i.isalpha():
    conso=conso+1
print("vowels are:",vowels)
print("conso are:",conso)
