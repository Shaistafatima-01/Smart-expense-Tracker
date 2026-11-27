import json
import uuid
from datetime import datetime
def load_expenses():
    try:
        with open("expenses.json", "r") as file:
            expenses = json.load(file)

            for expense in expenses:
                expense["amount"] = float(expense.get("amount", 0))
                if "category" not in expense:
                    expense["category"] = "Uncategorized"

            return expenses

    except FileNotFoundError:
        return []
expenses = load_expenses()
def update_expense(expenses, target_id, new_amount):
    try:
        new_amount = float(new_amount)

        if new_amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid number!")
        return

    for expense in expenses:
        if expense["id"] == target_id:
            expense["amount"] = new_amount
            print("Expense updated successfully!")
            return

    print("Expense not found!")
def update_description(expenses, target_id, new_description):
    found = False

    if not new_description.strip():
        print("Description cannot be empty!")
        return

    for expense in expenses:
        if expense["id"] == target_id:
            expense["description"] = new_description.strip()
            found = True
            print("Description updated successfully!")
            break

    if not found:
        print("Expense not found!")
def delete_expense(expenses, target_id):
    found = False

    for expense in expenses:
        if expense["id"] == target_id:
            expenses.remove(expense)
            found = True
            print("Expense deleted successfully!")
            break

    if not found:
        print("Id not found!")
def search_expense(expenses, target_id):
    found = False

    for expense in expenses:
        if expense["id"] == target_id:
            found = True
            print("Expense found:", expense)
            break

    if not found:
        print("Expense not found")
def append_expense(expenses, description, amount, category):

    if not description.strip():
        print("Description cannot be empty!")
        return

    try:
        amount = float(amount)
    except ValueError:
        print("Please enter a valid number!")
        return

    if amount <= 0:
        print("Amount must be greater than zero!")
        return

    new_expense = {
        "id": str(uuid.uuid4()),
        "description": description.strip(),
        "amount": amount,
        "category": category,
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    expenses.append(new_expense)
    print("Expense added successfully!")
def category_wise_total(expenses):
    if not expenses:
        print("No expenses recorded yet!")
        return
    category_total = {}
    for expense in expenses:
        category = expense.get("category","uncategorized")
        amount = float(expense.get("amount", 0))
        if category in category_total:
            category_total[category] += amount
        else:
            category_total[category] =amount


    for category, total in category_total.items():
        print("category:", category, "total:",total)
def total_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet!")
        return

    total = 0

    for expense in expenses:
        total += float(expense.get("amount", 0))

    print("Total expenses:", total)
def search_by_description(expenses, search_text):
    if not search_text.strip():
        print("Enter something to search!")
        return

    found = False

    for expense in expenses:
        if search_text.lower() in expense["description"].lower():
            found = True
            print("Expense found:", expense)

    if not found:
        print("Expense not found!")
def filter_by_category(expenses, target_category):
    found = False
    target_category = target_category.strip()
    if not target_category:
        print("Enter a category to filter:")
        return

    for expense in expenses:
        if expense["category"].lower() == target_category.lower():
            found = True
            print("Expense found:", expense)

    if not found:
        print("No expenses found in this category!")
def target_date(expenses, target_date):
    found = False
    try:
        target_date = datetime.strptime(target_date, "%Y-%m-%d")
    except ValueError:
        print("Enter a valid date in the format yy-mm-dd")
        return
    for expense in expenses:
        if expense["date"].lower() == target_date.strftime("%Y-%m-%d").lower():
            found = True
            print("Expense found:", expense)
            break
    if not found:
        print("no expense found in this date")
def filter_by_date_range(expenses, start_date, end_date):
    found = False

    try:
        start_date = datetime.strptime(start_date, "%Y-%m-%d")
        end_date = datetime.strptime(end_date, "%Y-%m-%d")
    except ValueError:
        print("Enter date in YYYY-MM-DD format")
        return

    if start_date > end_date:
        print("Start date cannot be after end date!")
        return

    for expense in expenses:
        expense_date = datetime.strptime(
            expense["date"], "%Y-%m-%d"
        )

        if start_date <= expense_date <= end_date:
            found = True
            print("Expense found:", expense)

    if not found:
        print("Expense not found!")
def monthly_report(expenses, target_month):

    try:
        datetime.strptime(target_month, "%Y-%m")
    except ValueError:
        print("Enter month in YYYY-MM format!")
        return

    total = 0
    count = 0

    for expense in expenses:
        expense_month = expense["date"][:7]

        if expense_month == target_month:
            total += float(expense["amount"])
            count += 1

    print("Monthly total:", total)
    print("Expense count:", count)
def monthly_budget_report(expenses, target_month, budget):
    try:
        budget = float(budget)

        if budget <= 0:
            print("Budget must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid budget!")
        return
    try:
        datetime.strptime(target_month, "%Y-%m")
    except ValueError:
        print("Enter month in YYYY-MM format!")
        return

    if not datetime.strptime(target_month, "%Y-%m"):
        return

    total = 0
    count = 0

    for expense in expenses:
        expense_month = expense["date"][:7]

        if expense_month == target_month:
            total += float(expense["amount"])
            count += 1

    remaining = budget - total

    print("Monthly budget report for", target_month)
    print("Expense count:", count)
    print("Total expenses:", total)
    print("Budget:", budget)
    print("Remaining:", remaining)

    if remaining < 0:
        print("Your budget is exceeded!")
    else:
        print("You are within budget!")
def sort_expenses_by_amount(expenses):
    if not expenses:
        print("No expenses available to sort!")
        return

    sorted_expenses = sorted(
        expenses,
        key=lambda expense: expense["amount"],
        reverse=True
    )

    for expense in sorted_expenses:
        print("Expense:", expense)
def sort_expense_by_date(expenses):
    if not expenses:
        print("No expenses available to sort!")
        return

    sorted_expense = sorted(
        expenses,
        key=lambda expense: expense["date"]
    )

    for expense in sorted_expense:
        print("Expense:", expense)
def save_expenses(expenses):
    with open("expenses.json","w") as file:
        json.dump(expenses, file, indent=4)
    print("Expenses saved successfully!")
def validate_date(date_text):
    try:
        return datetime.strptime(date_text, "%Y-%m-%d").date()
    except ValueError:
        print("Invalid date! Use YYYY-MM-DD.")
        return None
while True:
    print("\n===== SMART EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Update Amount")
    print("4. Update Description")
    print("5. Delete Expense")
    print("6. Search Expense")
    print("7. Total Expenses")
    print("8. Category-wise Total")
    print("10. Search by Description")
    print("11. Filter by Category")
    print("12. Filter by Date")
    print("13. Filter by Date Range")
    print("14. Monthly Report")
    print("15. Monthly Budget Report")
    print("16. Sort Expenses by Amount")
    print("17. Sort Expenses by Date")
    print("18. Save and Exit")
 
    choice = input("Enter your choice: ")

    if choice == "1":
        description = input("Enter expense description: ")
        amount = input("Enter amount: ")
        category = input("Enter category: ")

        append_expense(expenses, description, amount, category)
    save_expenses(expenses)

        save_expenses(expenses)
    elif choice == "2":
        if not expenses:
            print("No expenses recorded yet!")

        else:
            for expense in expenses:
                print("----------------------")
                print("ID:", expense["id"])
                print("Description:", expense["description"])
                print("Amount: ₹", expense["amount"])
                print("Category:", expense["category"])
                print("Date:", expense["date"])

    elif choice == "3":
        target_id = input("Enter expense ID: ")
        new_amount = input("Enter new amount: ")

        update_expense(expenses, target_id, new_amount)
        save_expenses(expenses)

    elif choice == "4":
        target_id = input("Enter expense ID: ")
        new_description = input("Enter new description: ")

        update_description(expenses, target_id, new_description)
        save_expenses(expenses)
    
    elif choice == "5":
        target_id = input("Enter expense ID to delete: ")

        delete_expense(expenses, target_id)
        save_expenses(expenses)

    elif choice == "6":
        target_id = input("Enter expense ID to search: ")

        search_expense(expenses, target_id)

    elif choice == "7":
        total_expenses(expenses)

    elif choice == "8":
        category_wise_total(expenses)

    elif choice == "10":
        search_text = input("Enter description to search: ")
        search_by_description(expenses, search_text)
    elif choice == "11":
        target_category = input("Enter category: ")
        filter_by_category(expenses, target_category)
    elif choice == "12":
        date_input = input("Enter date (YYYY-MM-DD): ")
        target_date(expenses, date_input)
    elif choice == "13":
    
        start_date = input("Enter start date (YYYY-MM-DD): ")
        end_date = input("Enter end date (YYYY-MM-DD): ")

        filter_by_date_range(expenses, start_date, end_date)
    elif choice == "14":
        target_month = input("Enter month (YYYY-MM): ")
        monthly_report(expenses, target_month)
    elif choice == "15":
        target_month = input("Enter month (YYYY-MM): ")
        budget = input("Enter your monthly budget: ")

        monthly_budget_report(expenses, target_month, budget)
    elif choice == "16":
        sort_expenses_by_amount(expenses)
    elif choice == "17":
        sort_expense_by_date(expenses)
    elif choice == "18":
        save_expenses(expenses)
        print("Thank you for using Smart Expense Tracker!")
        break
    else:
        print("Invalid choice. Try again.")