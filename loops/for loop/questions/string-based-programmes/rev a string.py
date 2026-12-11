# Reverse a string using a for loop.

# using empty string

a=input("enter a string:")
rev=""
for i in a:
  rev=i+rev
print("reverse string is:",rev)

# using indexing

a=input("enter a string:")
rev=""
for i in range(len(a)-1,-1,-1):
  rev=rev+a[i]
print("reverse string is:",rev)