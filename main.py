## Inputs we need from the user
# Total rent
# Total food ordered for snacking
# Electricity units spend
# Charge per unit
# People living in room/flat

## Output
# Total amount you've to pay is

rent = int(input("Enter your hostel/flat rent = "))
food = int(input("Enter the amount spend on food = "))
electricity_spend = int(input("Enter the total of electricity spend = "))
charge_per_unit = int(input("Enter the charge per unit = "))
people = int(input(" Enter the number of person living in room/flat = "))

total_bill = electricity_spend * charge_per_unit

output = (food + rent + total_bill) // people

print("Each person will pay = ", output)