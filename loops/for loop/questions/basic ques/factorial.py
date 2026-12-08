
# factorial of a given number
a=int(input("Enter a number: "))
factorial=1
for i in range(1,a+1):
    factorial*=i
print("Factorial of the number is", factorial)

# reverse of the range can also be used to calculate factorial.
a=int(input("Enter a number: "))
factorial=1
for i in range(a,0,-1):
    factorial*=i
    print(i)
print("Factorial of the number is", factorial)