# Print only vowels from a string.

a=input("enter the string")
vowels=0
print("vowels are:",end=" ")
for i in a:
  if i.lower() in ('a','e','i','o','u'):
    print(i,end=" ")
  
#     vowels=vowels+1
# print("vowels are:",vowels)
