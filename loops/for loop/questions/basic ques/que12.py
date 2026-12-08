#sum of digits in a number and count of digits in a number.
# a=int(input("Enter a number: "))
# sum=0
# count=0
# prod=1
# while a>0:
#     digit=a%10
#     sum+=digit
#     count+=1
#     prod=prod*digit
#     a//=10

# print("Sum of digits in the number is", sum)
# print("Count of digits in the number is", count)
# print("Product of digits in the number is", prod)


# in for loop:
a=int(input("Enter a number: "))
sum=0
prod=1
for i in str(a):
    digit=int(i)
    sum+=digit
    prod*= digit
print("Sum of digits in the number is", sum)
print("Count of digits in the number is", len(str(a)))
print("Product of digits in the number is", prod)

# explanation: In the above code, we are taking input from the user and converting it into a string to iterate through each digit. We then convert each character back to an integer to calculate the sum and product of the digits. The count of digits is obtained by finding the length of the string representation of the number.