#reverse a number
a=int(input("Enter a number: "))
reverse=0
for i in range(len(str(a))):
    digit=a%10
    reverse=reverse*10+digit
    a//=10
print("reverse of a number:",reverse)


#without using range function
a=int(input("Enter a number: "))
reverse=0
for i in str(a):
    digit=a%10
    reverse=reverse*10+digit
    a//=10
print("reverse of a number:",reverse)


# # another approach
a=int(input("Enter a number: "))
reverse=" "
for i in str(a):
    reverse=i+reverse
print("reverse of a number,reverse:",reverse)