import json
import os
from datetime import datetime

# File to store expense records
FILE_NAME = "expenses.json"


# Load expenses from JSON file
def load_expenses():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Warning: Could not read expense file.")
            return []
    return []


# Save expenses into JSON file
def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# Generate a new expense ID
def generate_id(expenses):
    if not expenses:
        return 1
    return max(expense["id"] for expense in expenses) + 1


# Add a new expense
def add_expense(expenses):
    print("\n--- ADD EXPENSE ---")

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty.")
        return

    description = input("Enter description: ").strip()

    try:
        amount = float(input("Enter amount (Rs.): "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid amount.")
        return

    date = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()

    if date == "":
        date = datetime.now().strftime("%Y-%m-%d")
    else:
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format.")
            return

    expense = {
        "id": generate_id(expenses),
        "category": category.title(),
        "description": description,
        "amount": round(amount, 2),
        "date": date
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("\nExpense added successfully!")


# Display all expenses
def view_expenses(expenses):
    print("\n--- ALL EXPENSES ---")

    if not expenses:
        print("No expenses found.")
        return

    print("-" * 75)
    print(f"{'ID':<5}{'Category':<15}{'Description':<20}{'Amount':<15}{'Date':<15}")
    print("-" * 75)

    for expense in expenses:
        print(
            f"{expense['id']:<5}"
            f"{expense['category']:<15}"
            f"{expense['description'][:19]:<20}"
            f"Rs.{expense['amount']:<11.2f}"
            f"{expense['date']:<15}"
        )

    print("-" * 75)


# Search expenses by category
def search_expense(expenses):
    print("\n--- SEARCH EXPENSE ---")

    category = input("Enter category to search: ").strip().lower()

    found = [
        expense for expense in expenses
        if expense["category"].lower() == category
    ]

    if not found:
        print("No expenses found in this category.")
        return

    for expense in found:
        print(
            f"ID: {expense['id']} | "
            f"Category: {expense['category']} | "
            f"Amount: Rs.{expense['amount']:.2f} | "
            f"Date: {expense['date']}"
        )


# Delete an expense
def delete_expense(expenses):
    print("\n--- DELETE EXPENSE ---")

    try:
        expense_id = int(input("Enter expense ID to delete: "))
    except ValueError:
        print("Please enter a valid ID.")
        return

    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)
            save_expenses(expenses)
            print("Expense deleted successfully!")
            return

    print("Expense ID not found.")


# Calculate total expenses
def total_expenses(expenses):
    print("\n--- TOTAL EXPENSES ---")

    total = sum(expense["amount"] for expense in expenses)

    print(f"Total Expenses: Rs.{total:.2f}")


# Display monthly expense report
def monthly_report(expenses):
    print("\n--- MONTHLY REPORT ---")

    month = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month format.")
        return

    monthly_expenses = [
        expense for expense in expenses
        if expense["date"].startswith(month)
    ]

    if not monthly_expenses:
        print("No expenses found for this month.")
        return

    total = sum(expense["amount"] for expense in monthly_expenses)

    print(f"\nReport for: {month}")
    print(f"Number of Expenses: {len(monthly_expenses)}")
    print(f"Total Monthly Spending: Rs.{total:.2f}")


# Display highest expense
def highest_expense(expenses):
    print("\n--- HIGHEST EXPENSE ---")

    if not expenses:
        print("No expenses available.")
        return

    highest = max(expenses, key=lambda expense: expense["amount"])

    print(f"Category: {highest['category']}")
    print(f"Description: {highest['description']}")
    print(f"Amount: Rs.{highest['amount']:.2f}")
    print(f"Date: {highest['date']}")


# Main menu
def main():
    expenses = load_expenses()

    while True:
        print("\n================================")
        print("      SMART EXPENSE TRACKER")
        print("================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search Expense by Category")
        print("4. Delete Expense")
        print("5. Calculate Total Expenses")
        print("6. Monthly Expense Report")
        print("7. View Highest Expense")
        print("8. Exit")
        print("================================")

        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            search_expense(expenses)

        elif choice == "4":
            delete_expense(expenses)

        elif choice == "5":
            print("option 5 is selected")
            total_expenses(expenses)
            

        elif choice == "6":
            monthly_report(expenses)

        elif choice == "7":
            print("option 7 is selected")
            highest_expense(expenses)

        elif choice == "8":
            print("Thank you for using Smart Expense Tracker!")
            break

        else:
            print("Invalid choice. Please select 1 to 8.")


# Program execution starts here
if __name__ == "__main__":
    main()