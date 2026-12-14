a = input("Enter first string: ")
b = input("Enter second string: ")

if(len(a)==len(b)):
  i=0
  while(i<len(a)):
      if(a[i] in b):
        b=b.replace(a[i],"",1)
      else:
        break
      i+=1
  if(i==len(a)):
    print("it is anagram")
  else:
    print("it is not anagram")
else:
  print("not anagram")