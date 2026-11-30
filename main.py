from models import Expense
from storage import save_expenses,load_expenses
import math


def show_menu():
    print("\n--- Expense Tracker ---")
    print("1. Add expense")
    print("2. List expenses")
    print("3. Quit")



def get_title():
    while True:
        title = input("Title: ").strip()
        if title:
            return title
        print("Error: title cannot be empty.")


def get_amount():
    while True:
        raw = input("Amount: ").strip()
        try:
            amount = float(raw)
        except ValueError:
            print("Error: amount must be a number.")
            continue

        if not math.isfinite(amount) or amount <= 0:
            print("Error: amount must be greater than 0.")
            continue

        return amount


def get_category():
    while True:
        category = input("Category: ").strip()
        if category:
            return category
        print("Error: category cannot be empty.")

def add_expense(expenses):
    title = get_title()
    amount = get_amount()
    category = get_category()

    new_id = max((e.id for e in expenses), default=0) + 1

    expense = Expense(new_id, title, amount, category)
    expenses.append(expense)
    save_expenses(expenses)

    print("Expense added!")


def list_expenses(expenses):
    if not expenses:
        print("No expenses yet.")
        return

    for e in expenses:
        print(e)


def main():
    expenses = load_expenses()

    while True:
        show_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            list_expenses(expenses)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option, try again.")

if __name__ == "__main__":
    main()