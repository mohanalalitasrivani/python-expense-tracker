import csv
import os

FILE_NAME = "expenses.csv"

# Create file if it doesn't exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Description", "Amount"])


# Function to add expense
def add_expense():
    desc = input("Enter expense description: ")
    amount = input("Enter expense amount: ")

    with open(FILE_NAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([desc, amount])

    print("Expense added successfully!\n")


# Function to view expenses
def view_expenses():
    print("\n--- All Expenses ---")

    with open(FILE_NAME, "r") as f:
        reader = csv.reader(f)
        next(reader)  # Skip header

        for row in reader:
            print(f"Item: {row[0]}, Amount: {row[1]}")

    print()


# Function to calculate total expenses
def total_expenses():
    total = 0

    with open(FILE_NAME, "r") as f:
        reader = csv.reader(f)
        next(reader)  # Skip header

        for row in reader:
            total += float(row[1])

    print(f"\nTotal Expenses: {total}\n")


# Main menu
while True:
    print("===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total Expenses")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "4":
        print("Exiting Expense Tracker...")
        break

    else:
        print("Invalid choice! Please try again.\n")