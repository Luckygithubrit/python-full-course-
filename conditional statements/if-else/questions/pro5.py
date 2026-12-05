# A restaurant accepts online orders only if the order amount is ₹200 or more. Accept the order amount and display whether the order can be placed or not.

order_amount = int(input("Enter the order amount: "))
if order_amount >= 200:
    print("Order can be placed.")
else:
    print("Order cannot be placed.")
