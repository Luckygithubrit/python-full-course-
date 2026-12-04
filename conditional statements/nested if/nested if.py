# nested if is a conditional statement that allows you to check multiple conditions by placing one if statement inside another. This is useful when you need to make decisions based on more than one condition.

# ex 1
a=10
if a>5:
    print("a is greater than 5")# a is greater than 5
    if a>8:
        print("a is also greater than 8")# a is also greater than 8
    else:
        print("a is not greater than 8")# a is not greater than 8

# ex 2
b=int(input("Enter a number: "))
if b>0:
    print("b is a positive number")# b is a positive number
    if b>10:
        print("b is also greater than 10")# b is also greater than 10
    else:
        print("b is not greater than 10")# b is not greater than 10



# ex 3
c=int(input("Enter a number: "))
if c>0:
    print("c is a positive number")
    if c>10:
        print("c is also greater than 10")
    else:
        print("c is not greater than 10")
else:
    print("c is not a positive number")
