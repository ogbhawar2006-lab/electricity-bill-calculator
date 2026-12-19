
import csv
from datetime import datetime

transactions = []

def add_transaction():
    date = input("Enter date (DD-MM-YYYY): ")
    category = input("Enter category: ")
    transaction_type = input("Income or Expense: ").lower()
    amount = float(input("Enter amount: "))

    transactions.append({
        "Date": date,
        "Category": category,
        "Type": transaction_type,
        "Amount": amount
    })

    print("Transaction added successfully!")

def generate_report():
    total_income = 0
    total_expense = 0

    for t in transactions:
        if t["Type"] == "income":
            total_income += t["Amount"]
        elif t["Type"] == "expense":
            total_expense += t["Amount"]

    balance = total_income - total_expense

    print("\n----- TRANSACTION REPORT -----")
    print("Total Income:", total_income)
    print("Total Expense:", total_expense)
    print("Remaining Balance:", balance)

    with open("transaction_report.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["Date", "Category", "Type", "Amount"]
        )

        writer.writeheader()
        writer.writerows(transactions)

    print("Report saved successfully!")

while True:
    print("\n1. Add Transaction")
    print("2. Generate Report")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_transaction()
    elif choice == "2":
        generate_report()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
