# An ATM has a balance of ₹10,000. Ask the user to enter the withdrawal amount. If the withdrawal amount is less than or equal to the available balance, display "Withdrawal Successful"; otherwise, display "Insufficient Balance".


atm=10000
withdrawal_amount=int(input("Enter the withdrawal amount: "))
a=0
if withdrawal_amount <= atm:
    print("Withdrawal Successful")
    a=atm-withdrawal_amount
    print(f"Remaining Balance: ₹{a}")
else:
    print("Insufficient Balance")
    