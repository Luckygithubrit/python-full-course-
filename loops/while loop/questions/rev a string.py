a=input("enter a string:")
i=0
rev=""
while(i<len(a)):
  rev=a[i]+rev
  i+=1
print("reverse string is:",rev)