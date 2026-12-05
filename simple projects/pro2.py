# A cinema offers tickets at ₹150 for adults and ₹100 for children. Accept the person's age. If the age is 18 or above, display the adult ticket price; otherwise, display the child ticket price.

adult = 150
child = 100
age = int(input("Enter the person's age: "))
if age >= 18:
    print(f"Adult Ticket Price: ₹{adult}")
else:
    print(f"Child Ticket Price: ₹{child}")
    
    