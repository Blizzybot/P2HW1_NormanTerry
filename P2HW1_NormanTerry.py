# Terry Norman
# March 8, 2026
# P2HW1
# This program calculates travel expenses and displays a budget summary for the user.

print("This Program calculates and displays travel expenses\n")
print()

destination = input("Enter your travel destination: ")
budget = float(input("Enter your travel budget: $"))
gas = float(input("Enter the amount for gas: $"))
accommodation = float(input("Enter the amount for accommodation: $"))
food = float(input("Enter the amount for food: $"))
print()
expenses = gas + accommodation + food
remaining_budget = budget - expenses
print("-----Travel Expenses-----")
print()
print(f"{'Location:':<20} {destination}")
print(f"{'Budget:':<20} ${budget:.2f}")
print(f"{'Gas:':<20} ${gas:.2f}")
print(f"{'Accommodation:':<20} ${accommodation:.2f}")
print(f"{'Food:':<20} ${food:.2f}")
print()
print("-------------------------------")
print()
print(f"{'Remaining Balance:':<20} ${remaining_budget:.2f}")