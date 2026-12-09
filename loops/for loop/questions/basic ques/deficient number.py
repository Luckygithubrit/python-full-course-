a=int(input("Enter a number:"))
sum=0
for i in range(1,a):
    if(a%i==0):
        sum=sum+i 
if(sum<a):
    print(a, "is an deficient Number")
else:
    print(a, "is not an deficienmt Number")