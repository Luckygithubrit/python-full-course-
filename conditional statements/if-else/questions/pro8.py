# A company provides a bonus of ₹5,000 to employees who have completed at least 2 years of service. Accept the employee's experience in years and display the bonus amount or "Not Eligible for Bonus"

experience = int(input("Enter the employee's experience in years: "))
if experience >= 2:
    print("Bonus Amount: ₹5000")  
else:
    print("Not Eligible for Bonus") 
    