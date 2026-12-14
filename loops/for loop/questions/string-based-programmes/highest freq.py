a = input("Enter the string: ")
d = {}

for i in a:
  if i in d:
    d[i] = d[i] + 1
  else:
    d[i] = 1

high = 0
char = ""

for i in d:
  if (d[i]>high):
    high=d[i]
    char=i
  

print("Highest frequency character:",char)
print("Frequency:",high)