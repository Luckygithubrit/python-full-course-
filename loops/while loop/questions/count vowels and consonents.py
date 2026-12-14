# Count consonants in a string and vowels
a=input("enter the string:")
vowels=0
conso=0
i=0
while(i<len(a)):
  if a[i].lower() in ('a','e','i','o','u'):
    vowels=vowels+1
  elif a[i].isalpha():
    conso=conso+1
  i+=1
print("vowels are:",vowels)
print("conso are:",conso)