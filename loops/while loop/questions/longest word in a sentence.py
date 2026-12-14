a = input("Enter the string: ")
b = a.split()
i = 0
long = ""
while(i<len(b)):
  if(len(b[i])>len(long)):
    long=b[i]
  i+=1
print("longest string is:",long)
print("length:",len(long))





