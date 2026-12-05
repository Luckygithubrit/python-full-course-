# Accept the number of electricity units consumed. If the consumption is below or equal to 100 units, calculate the bill at ₹3 per unit. Otherwise, calculate the bill at ₹5 per unit.

electricity_units = int(input("Enter the number of electricity units consumed: "))
if electricity_units <= 100:
    bill= electricity_units * 3
else:
    bill= electricity_units * 5

print(f"Bill Amount: ₹{bill}") 


