import json
import os

FILE_NAME = "expenses.json"

def load_expenses():
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r") as file:
        return json.load(file)

def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

def add_expense(expenses):
    name = input("Expense name: ")

    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Invalid amount.")
        return

    expenses.append({
        "name": name,
        "amount": amount
    })

    save_expenses(expenses)
    print("Expense added successfully.")

def view_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    total = 0

    print("\n===== Expenses =====")

    for index, expense in enumerate(expenses, start=1):
        print(f"{index}. {expense['name']} - ₱{expense['amount']:.2f}")
        total += expense["amount"]

    print(f"\nTotal Expenses: ₱{total:.2f}")

def delete_expense(expenses):
    if not expenses:
        print("No expenses to delete.")
        return

    view_expenses(expenses)

    try:
        choice = int(input("Enter expense number to delete: "))
    except ValueError:
        print("Invalid input.")
        return

    if 1 <= choice <= len(expenses):
        removed = expenses.pop(choice - 1)
        save_expenses(expenses)
        print(f"{removed['name']} deleted.")
    else:
        print("Invalid expense number.")

def main():
    expenses = load_expenses()

    while True:
        print("\n===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            delete_expense(expenses)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")

main()