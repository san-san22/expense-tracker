import json
import os
from datetime import datetime

# file where expenses get saved
FILENAME = "expenses.json"

# main list that holds all expenses
expenses = []


def load_expenses():
    # load data from json file when program starts
    global expenses

    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as file:
            try:
                expenses = json.load(file)
            except:
                # file empty or broken so just start fresh
                expenses = []
    else:
        expenses = []


def save_expenses():
    # save current list into json file
    with open(FILENAME, "w") as file:
        json.dump(expenses, file, indent=4)


def add_expense():
    name = input("Enter expense name: ")
    category = input("Enter category: ")

    # keep asking till amount is valid
    while True:
        amount_input = input("Enter amount: ")
        try:
            amount = float(amount_input)
            break
        except ValueError:
            print("Invalid amount. Please enter a number, for example 250 or 99.50.")

    # get date and time automatically
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M:%S")

    expense = {
        "name": name,
        "category": category,
        "amount": amount,
        "date": date_str,
        "time": time_str
    }

    expenses.append(expense)
    save_expenses()

    print("Expense added successfully.\n")


def view_expenses():
    if not expenses:
        print("No expenses found.\n")
        return

    for i, expense in enumerate(expenses, start=1):
        print("Expense", i)
        print("  Name     :", expense["name"])
        print("  Category :", expense["category"])
        print("  Amount   :", expense["amount"])
        print("  Date     :", expense["date"])
        print("  Time     :", expense["time"])
        print("-" * 30)
    print()


def update_expense():
    if not expenses:
        print("No expenses found.\n")
        return

    view_expenses()

    # ask till we get valid index
    while True:
        index_input = input("Enter expense number to update: ")
        try:
            index = int(index_input)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if 1 <= index <= len(expenses):
            break
        else:
            print("Please enter a number between 1 and", len(expenses))

    # -1 since list starts at 0
    expense = expenses[index - 1]

    print("Leave a field empty and press Enter to keep the current value.")

    new_name = input("Enter new name (current: " + expense["name"] + "): ")
    if new_name != "":
        expense["name"] = new_name

    new_category = input("Enter new category (current: " + expense["category"] + "): ")
    if new_category != "":
        expense["category"] = new_category

    new_amount_input = input("Enter new amount (current: " + str(expense["amount"]) + "): ")
    if new_amount_input != "":
        try:
            expense["amount"] = float(new_amount_input)
        except ValueError:
            print("Invalid amount entered. Amount was not changed.")

    save_expenses()
    print("Expense updated successfully.\n")


def remove_expense():
    if not expenses:
        print("No expenses found.\n")
        return

    view_expenses()

    while True:
        index_input = input("Enter expense number to remove: ")
        try:
            index = int(index_input)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if 1 <= index <= len(expenses):
            break
        else:
            print("Please enter a number between 1 and", len(expenses))

    # pop removes and returns it
    removed = expenses.pop(index - 1)
    save_expenses()

    print("Removed:", removed["name"], "-", removed["amount"])
    print()


def search_expense():
    if not expenses:
        print("No expenses found.\n")
        return

    category_query = input("Enter category to search: ")
    category_query = category_query.strip().lower()

    found_count = 0

    # normal for loop no shortcuts
    for expense in expenses:
        expense_category = expense["category"].strip().lower()
        if expense_category == category_query:
            found_count = found_count + 1
            print("Name    :", expense["name"])
            print("Amount  :", expense["amount"])
            print("Date    :", expense["date"])
            print("-" * 30)

    if found_count == 0:
        print("No expenses found in category:", category_query)

    print()


def total_expense():
    if not expenses:
        print("No expenses found.\n")
        return

    total = 0
    for expense in expenses:
        total = total + expense["amount"]

    print("Total Expense =", total)
    print()


def main():
    load_expenses()

    while True:
        print("===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Update Expense")
        print("4. Remove Expense")
        print("5. Search Expense")
        print("6. Total Expense")
        print("7. Exit")

        choice = input("Choose an option (1-7): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            update_expense()
        elif choice == "4":
            remove_expense()
        elif choice == "5":
            search_expense()
        elif choice == "6":
            total_expense()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 7.\n")


if __name__ == "__main__":
    main()
