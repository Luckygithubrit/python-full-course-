a = input("Enter the string: ")
ch = input("Enter the character: ")

i = 0
first = -1
last = -1
while i < len(a):
    if a[i] == ch:
        if first == -1:
            first = i
        
          
        last = i
    i += 1

print("First occurrence:", first)
print("Last occurrence:", last)