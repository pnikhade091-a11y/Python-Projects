#Rent Calculator using python

"""
This program calculates the monthly rent based on the user's input for 
the total rent amount and the number of months they want to pay for. 

Total rent
Total people staying in the room/house
total food order for snacks and drinks
electricity units spend
charge per unit of electricity
output
total amount you've to pay for rent, food, and electricity

"""
rent = int(input("Enter the total rent amount: "))
food = int(input("Enter the total food order for snacks and drinks: "))
electricity_units = int(input("Enter the electricity units spent: "))
charge_per_unit = int(input("Enter the charge per unit of electricity: "))
person = int(input("Enter the total number of people staying in the room/house: "))

total_electricity_bill = electricity_units * charge_per_unit
total_amount = rent + food + total_electricity_bill
amount_per_person = total_amount / person
print("Total amount to be paid:", total_amount)
print("Amount per person:", amount_per_person)