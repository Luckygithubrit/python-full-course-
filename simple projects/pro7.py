# Accept the current mobile battery percentage. If the battery percentage is below 20, display "Low Battery – Please Charge"; otherwise, display "Battery Level Normal".


battery_percentage = int(input("Enter the current mobile battery percentage: "))
if battery_percentage < 20:
    print("Low Battery – Please Charge")
else:
    print("Battery Level Normal")
