# A bank provides personal loans to customers whose monthly salary is ₹30,000 or more. Accept the salary and display "Eligible for Loan" or "Not Eligible for Loan".

salary = int(input("Enter the monthly salary: "))
if salary >= 30000:
    print("Eligible for Loan")
else:
    print("Not Eligible for Loan")