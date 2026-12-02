import json
import os

monthly_budget=500

FILE_NAME = "expenses.json"

if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        expenses = json.load(file)
else:
    expenses = []

while True:
    print("\nExpense Tracker")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        item = input("Expense name: ")
        category=input("category:")
        amount = float(input("Amount: "))

        expenses.append({
            "item": item,
            "amount": amount,
            "category" : category
        })

        with open(FILE_NAME, "w") as file:
            json.dump(expenses, file, indent=4)

    elif choice == "2":
        total = 0

        for expense in expenses:
            print(f"{expense['item']} | "
              f"{expense['category']} | "
              f"${expense['amount']}")
            total += expense["amount"]

        print(f"Total: ${total}")
        if total>monthly_budget:
                    print("WARNING: Budget exceeded!")    
                
        food_total = 0

        for expense in expenses:
         if expense["category"].lower() in ["food", "grocery", "groceries"]:
            food_total += expense["amount"]

        if total > 0:

         percent = (food_total / total ) * 100

         print(f"You spent " f"{percent:.1f}% "f"of your budget on food.")

    elif choice == "3":
        break