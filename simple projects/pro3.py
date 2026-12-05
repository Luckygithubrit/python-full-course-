# A shopping mall offers free delivery for orders of ₹999 or more. Accept the purchase amount and display "Free Delivery" or "Delivery Charges Applicable".


delivery_free= 999
purchase_amount= int(input("Enter the purchase amount: "))
if purchase_amount >= delivery_free:  
    print("Free Delivery")  
else:  
    print("Delivery Charges Applicable")  
    
    