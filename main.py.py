import csv
import os
from datetime import date

FILE = "transactions.csv"
BUDGET_FILE = "budgets.csv"

# Create transaction file
if not os.path.exists(FILE):
    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Type", "Amount", "Category", "Date", "Description"])


# Add income or expense
def add_transaction():

    print("\n1. Income")
    print("2. Expense")

    choice = input("Enter choice: ")

    if choice == "1":
        t_type = "Income"
    elif choice == "2":
        t_type = "Expense"
    else:
        print("Invalid choice!")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be positive!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    category = input("Enter category: ")
    description = input("Enter description: ")
    transaction_date = input(
        "Enter date (YYYY-MM-DD) or press Enter for today: "
    )

    if transaction_date == "":
        transaction_date = str(date.today())

    try:
        date.fromisoformat(transaction_date)
    except ValueError:
        print("Invalid date!")
        return

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)

        writer.writerow([
            t_type,
            amount,
            category,
            transaction_date,
            description
        ])

    print("Transaction added successfully!")


# Calculate balance
def calculate_balance():

    income = 0
    expenses = 0

    with open(FILE, "r") as f:
        reader = csv.DictReader(f)

        for row in reader:
            if row["Type"] == "Income":
                income += float(row["Amount"])

            elif row["Type"] == "Expense":
                expenses += float(row["Amount"])

    balance = income - expenses

    print("\nTotal Income:", income)
    print("Total Expenses:", expenses)
    print("Remaining Balance:", balance)


# View transaction history
def view_transactions():

    with open(FILE, "r") as f:
        reader = csv.DictReader(f)

        print("\n--- Transaction History ---")

        found = False

        for row in reader:
            found = True
            print(
                row["Date"],
                row["Type"],
                row["Category"],
                row["Amount"],
                row["Description"]
            )

        if not found:
            print("No transactions found.")


# Search transactions
def search_transaction():

    keyword = input("Enter category or description: ").lower()
    found = False

    with open(FILE, "r") as f:
        reader = csv.DictReader(f)

        for row in reader:
            if (keyword in row["Category"].lower()
                or keyword in row["Description"].lower()):

                print(row)
                found = True

    if not found:
        print("No matching transaction found.")


# Set monthly budget
def set_budget():

    category = input("Enter category: ")
    
    try:
        amount = float(input("Enter monthly budget: "))
        if amount <= 0:
            print("Budget must be positive!")
            return
    except ValueError:
        print("Invalid amount!")
        return

    budgets = {}

    if os.path.exists(BUDGET_FILE):
        with open(BUDGET_FILE, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                budgets[row["Category"]] = row["Amount"]

    budgets[category] = amount

    with open(BUDGET_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Category", "Amount"])

        for name, value in budgets.items():
            writer.writerow([name, value])

    print("Budget saved successfully!")


# Monthly report
def monthly_report():

    month = input("Enter month (YYYY-MM): ")

    try:
        date.fromisoformat(month + "-01")
    except ValueError:
        print("Invalid month format!")
        return

    income = 0
    expenses = 0
    category_expenses = {}

    with open(FILE, "r") as f:
        reader = csv.DictReader(f)

        for row in reader:
            if row["Date"].startswith(month):

                amount = float(row["Amount"])

                if row["Type"] == "Income":
                    income += amount

                elif row["Type"] == "Expense":
                    expenses += amount

                    category = row["Category"]
                    category_expenses[category] = (
                        category_expenses.get(category, 0) + amount
                    )

    print("\n--- Monthly Report ---")
    print("Month:", month)
    print("Income:", income)
    print("Expenses:", expenses)
    print("Balance:", income - expenses)

    for category, amount in category_expenses.items():
        print(category, ":", amount)


# Main menu
while True:

    print("\n====== EXPENSE TRACKER ======")
    print("1. Add Transaction")
    print("2. View Transactions")
    print("3. Calculate Balance")
    print("4. Set Monthly Budget")
    print("5. Search Transaction")
    print("6. Monthly Report")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_transaction()

    elif choice == "2":
        view_transactions()

    elif choice == "3":
        calculate_balance()

    elif choice == "4":
        set_budget()

    elif choice == "5":
        search_transaction()

    elif choice == "6":
        monthly_report()

    elif choice == "7":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Try again.")