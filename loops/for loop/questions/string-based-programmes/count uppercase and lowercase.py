# Count uppercase and lowercase letters.
a=input("enter the string:")
upper=0
lower=0
for i in a:
  if i.islower():
    lower=lower+1
  elif i.isupper():
    upper+=1
print("count of lower case is:",lower)
print ("count of upper case is:",upper)
    