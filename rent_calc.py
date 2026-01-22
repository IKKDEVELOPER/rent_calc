print("Welcome to the Monthly Expense Calculator!")

rent = int(input("Enter the Hostel/Flat monthly rent amount: "))
divide = input("Do you share the rent with roommates? (yes/no): ").strip().lower()
if divide == 'yes':
    roommates = int(input("Enter the number of roommates (excluding yourself): "))
    rent = rent / (roommates + 1)
    print(f"Your share of the rent is: ${rent:.2f}")

utilities = int(input("Enter the monthly utilities amount ( water, internet, etc.): "))
food = int(input("Enter the monthly food expenses: "))
elec_unit = float(input("Enter the electricity unit rate (cost per unit): "))
elec_units_used = float(input("Enter the number of electricity units used in a month: "))

electricity_cost = elec_unit * elec_units_used
total_expenses = rent + utilities + food + electricity_cost 
print(f"\nTotal Monthly Expenses: ${total_expenses:.2f}\n")
print(f"Breakdown of Expenses:")
print(f"  Rent: ${rent:.2f}")
print(f"  Utilities: ${utilities:.2f}")
print(f"  Food: ${food:.2f}")
print(f"  Electricity: ${electricity_cost:.2f}")
print("Thank you for using the Monthly Expense Calculator!")


