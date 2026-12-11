# Count consonants in a string.
a=input("enter the string:")
# vowels=0
conso=0
for i in a:
  if i.lower() not in ('a','e','i','o','u') and i.isalpha():
    conso=conso+1
 
print("conso are:",conso)