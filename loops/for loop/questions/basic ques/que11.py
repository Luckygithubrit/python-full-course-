# sum of all even numbers from 1 to N. and count of even numbers from 1 to N.
a=int(input("Enter a number: "))
sum=0
count=0
for i in range(0,a+1,2):
    sum+=i  
    count=count+1
    if i==a:
      
        print("Sum of even numbers from 1 to", a, "is", sum)
        print("Count of even numbers from 1 to", a, "is", count)
        
    
# approach 2:
a=int(input("Enter a number: "))
sum=0
count=0
for i in range(0,a+1,2):
    
    if i%2==0:
      sum+=i  
      count=count+1
      
print("Sum of even numbers from 1 to", a, "is", sum)
print("Count of even numbers from 1 to", a, "is", count)


explan