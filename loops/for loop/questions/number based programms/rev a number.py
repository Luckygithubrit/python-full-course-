# Reverse a number.
a=int(input("enter a number"))
rev=0
for i in str(a):
  rev=int(i) + rev * 10
print("reverse number is:",rev)
  
# //indexing

a=input("enter a number")
rev=""
for i in range(len(a)-1,-1,-1):
  rev=rev+a[i]
print(rev)



a=input("enter a number")
rev=""
for i in a:
  rev=i+rev
print(rev)
