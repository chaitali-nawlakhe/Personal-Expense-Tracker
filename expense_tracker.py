import json
import os
from datetime import datetime

FILE = "expenses.json"

def load_expenses():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

expenses = load_expenses()

def save_expenses():
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent=4)

def add_expense():
    amount = float(input("Enter expense amount: "))
    category = input("Enter category: ")

    expenses.append({
        "amount": amount,
        "category": category,
        "date": datetime.today().strftime("%Y-%m-%d")
    })

    save_expenses()
    print("Expense added successfully!")

def show_expenses():
    if not expenses:
        print("No expenses found.")
        return

    for i, e in enumerate(expenses, start=1):
        print(i, e["category"], "-", e["amount"])

def total_expenses():
    total = sum(e["amount"] for e in expenses)
    print("Total Expenses:", total)

def monthly_report():
    month = datetime.now().strftime("%Y-%m")

    monthly_total = 0

    print("\n--- Monthly Expense Report ---")

    for e in expenses:
        if e.get("date", "").startswith(month):
            print(e["category"], "-", e["amount"])
            monthly_total += e["amount"]

    print("Monthly Total:", monthly_total)

def delete_expense():
    if not expenses:
        print("No expenses to delete.")
        return

    show_expenses()

    try:
        number = int(input("Enter expense number to delete: "))

        if 1 <= number <= len(expenses):
            removed = expenses.pop(number - 1)
            save_expenses()
            print("Expense deleted successfully!")
        else:
            print("Invalid expense number!")

    except ValueError:
        print("Please enter a valid number!")

while True:
    print("\n--- Personal Expense Tracker ---")
    print("1. Add Expense")
    print("2. Show Expenses")
    print("3. Total Expenses")
    print("4. Delete Expense")
    print("5. Monthly Expense Report")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        show_expenses()
    elif choice == "3":
        total_expenses()
    elif choice == "4":
        delete_expense()
    elif choice == "5":
        monthly_report()
    elif choice == "6":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")