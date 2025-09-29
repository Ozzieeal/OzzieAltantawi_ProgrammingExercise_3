# OzzieAltantawi_ProgrammingExercise_3.py
# This program asks the user for monthly expenses, stores them, 
# and calculates the total, highest, and lowest expenses using the reduce method.

from functools import reduce

# CONSTANTS
CURRENCY_SYMBOL = "$"

# Function to collect expenses from the user
def get_expenses():
    # Initialize an empty list to store expenses
    expenses = []

    # Loop to ask user for expense type and amount
    while True:
        expense_type = input("Enter expense type (or 'done' to finish): ")

        # Break the loop if user is done entering expenses
        if expense_type.lower() == "done":
            break

        # Get the amount and validate input
        try:
            amount = float(input(f"Enter amount for {expense_type}: "))
        except ValueError:
            print(f"Error: '{expense_type}' amount is not valid. Please enter a number.")
            continue

        # Add the expense as a dictionary to the list
        expenses.append({"type": expense_type, "amount": amount})

    return expenses

# Function to calculate total, highest, and lowest expenses
def calculate_totals(expenses):
    # Total expenses using reduce
    total = reduce(lambda acc, e: acc + e["amount"], expenses, 0)

    # Highest expense using reduce
    highest = reduce(lambda e1, e2: e1 if e1["amount"] > e2["amount"] else e2, expenses)

    # Lowest expense using reduce
    lowest = reduce(lambda e1, e2: e1 if e1["amount"] < e2["amount"] else e2, expenses)

    return total, highest, lowest

# Main function
def main():
    # Greet the user
    print("Monthly Expenses Tracker")

    # Get expenses from the user
    expenses = get_expenses()

    # Check if any expenses were entered
    if not expenses:
        print("No expenses entered.")
        return

    # Calculate totals
    total, highest, lowest = calculate_totals(expenses)

    # Display results
    print("\nExpense Summary:")
    print(f"Total Expenses: {CURRENCY_SYMBOL}{total:.2f}")
    print(f"Highest Expense: {highest['type']} - {CURRENCY_SYMBOL}{highest['amount']:.2f}")
    print(f"Lowest Expense: {lowest['type']} - {CURRENCY_SYMBOL}{lowest['amount']:.2f}")

# Entry point of the program
if __name__ == "__main__":
    main()
