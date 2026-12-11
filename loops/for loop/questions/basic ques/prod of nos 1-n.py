# Find the product of numbers from 1 to N.



a=int(input("Enter a number: "))
pro=1
for i in range(1,a+1):
    pro*=i
print("Product of numbers from 1 to", a, "is", pro)