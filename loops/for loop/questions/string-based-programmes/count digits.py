# Count digits in a string.
a=input("enter the number")
digit=0
alpha=0
for i in a:
  if i.isdigit():
    digit+=1
  elif i.isalpha():
    alpha=alpha+1
    
    
print("digit count:",digit)
print("alpha count:",alpha)