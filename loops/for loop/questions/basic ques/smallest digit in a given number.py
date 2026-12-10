n=int(input("enter a numnber:"))
small=9
for i in str(n):
  if(int(i)<=small):
    small=int(i)
print("smallest digit is:",small)