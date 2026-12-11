

from datetime import datetime
from user import User
from income import Income
from expense import Expense
from expense_tracker import ExpenseTracker
from reports import ReportGenerator
from file_handler import FileHandler
from exceptions import InvalidTransactionError, InvalidBudgetError


# Initialize application objects
user = User()
tracker = ExpenseTracker()
storage = FileHandler()
report = ReportGenerator(tracker)


def load_application_data():
    """Retrieve saved data when application starts."""

    try:
        # Load user profile
        records = storage.load_data("users")

        if records:
            row = records[0]
            user.name = row[0]
            user.age = int(row[1])
            user.email = row[2]
            user.phone = row[3]

        # Load income
        for row in storage.load_data("income"):
            if len(row) == 5:
                tracker.incomes.append(
                    Income(row[0], float(row[1]), row[2],
                           row[3], row[4])
                )

        # Load expenses
        for row in storage.load_data("expenses"):
            if len(row) == 5:
                tracker.expenses.append(
                    Expense(row[0], float(row[1]), row[2],
                            row[3], row[4])
                )

        # Load budgets
        for row in storage.load_data("budget"):
            if len(row) == 2:
                tracker.budget.set_budget(
                    row[0], float(row[1])
                )

    except (ValueError, IndexError, InvalidBudgetError) as error:
        print("Some saved data could not be loaded:", error)

    except OSError as error:
        print("File loading error:", error)


def save_profile():
    storage.save_data(
        "users",
        [[user.name, user.age, user.email, user.phone]]
    )


def save_income():
    storage.save_data(
        "income",
        [item.to_list() for item in tracker.incomes]
    )


def save_expenses():
    storage.save_data(
        "expenses",
        [item.to_list() for item in tracker.expenses]
    )


def save_budgets():
    storage.save_data(
        "budget",
        [[month, amount]
         for month, amount in tracker.budget.monthly_budgets.items()]
    )


def add_income():
    try:
        transaction_id = input("Enter transaction ID: ").strip()

        if not transaction_id or tracker.search_transaction(transaction_id):
            raise InvalidTransactionError(
                "Transaction ID is empty or already exists."
            )

        amount = float(input("Enter income amount: "))

        if amount <= 0:
            raise InvalidTransactionError(
                "Amount must be positive."
            )

        date = input("Enter date (YYYY-MM-DD): ")
        datetime.strptime(date, "%Y-%m-%d")

        description = input("Enter description: ")
        source = input("Enter income source: ")

        item = Income(
            transaction_id, amount, date, description, source
        )

        tracker.add_transaction(item, "income")
        save_income()

        print("Income record added successfully!")

    except (ValueError, InvalidTransactionError) as error:
        print("Error:", error)

    except OSError as error:
        print("File error:", error)


def add_expense():
    try:
        transaction_id = input("Enter transaction ID: ").strip()

        if not transaction_id or tracker.search_transaction(transaction_id):
            raise InvalidTransactionError(
                "Transaction ID is empty or already exists."
            )

        amount = float(input("Enter expense amount: "))

        if amount <= 0:
            raise InvalidTransactionError(
                "Amount must be positive."
            )

        date = input("Enter date (YYYY-MM-DD): ")
        datetime.strptime(date, "%Y-%m-%d")

        description = input("Enter description: ")

        print("Available Categories:", Expense.CATEGORIES)

        category = input("Enter category: ").title()

        if category not in Expense.CATEGORIES:
            raise ValueError("Invalid expense category.")

        item = Expense(
            transaction_id, amount, date, description, category
        )

        tracker.add_transaction(item, "expense")
        save_expenses()

        print("Expense record added successfully!")

    except (ValueError, InvalidTransactionError) as error:
        print("Error:", error)

    except OSError as error:
        print("File error:", error)


def display_records(records):
    if not records:
        print("No records available.")
        return

    for index, item in enumerate(records, start=1):
        print("\nRecord:", index)
        item.display()


def view_income():
    display_records(tracker.incomes)


def view_expenses():
    display_records(tracker.expenses)


def view_all_transactions():
    display_records(tracker.incomes + tracker.expenses)


def search_transaction():
    transaction_id = input("Enter transaction ID: ")

    item = tracker.search_transaction(transaction_id)

    if item is None:
        print("Transaction not found.")
    else:
        print("Transaction found!")
        item.display()


def update_transaction():
    transaction_id = input("Enter transaction ID: ")

    if tracker.update_transaction(transaction_id):
        save_income()
        save_expenses()


def delete_transaction():
    transaction_id = input("Enter transaction ID: ")

    item = tracker.search_transaction(transaction_id)

    if item is None:
        print("Transaction not found.")
        return

    item.display()

    confirmation = input(
        "Are you sure you want to delete? (yes/no): "
    ).lower()

    if confirmation == "yes":

        is_income = item in tracker.incomes

        if tracker.delete_transaction(transaction_id):
            if is_income:
                save_income()
            else:
                save_expenses()

            print("Transaction deleted successfully.")

    else:
        print("Deletion cancelled.")


def set_budget():
    try:
        month = input("Enter month (YYYY-MM): ")

        datetime.strptime(month, "%Y-%m")

        amount = float(input("Enter monthly budget: "))

        tracker.budget.set_budget(month, amount)
        save_budgets()

        print("Monthly budget saved successfully.")

    except (ValueError, InvalidBudgetError) as error:
        print("Error:", error)


def view_budget_status():
    month = input("Enter month (YYYY-MM): ")

    expenses = tracker.total_expenses(month)
    budget = tracker.budget.get_budget(month)

    remaining = tracker.budget.remaining_budget(
        month, expenses
    )

    utilization = tracker.budget.utilization(
        month, expenses
    )

    print("\n========== BUDGET STATUS ==========")
    print("Monthly Budget: Rs.", budget)
    print("Monthly Expenses: Rs.", expenses)
    print("Remaining Budget: Rs.", remaining)
    print("Utilization:", round(utilization, 2), "%")

    status = (
        "Within Budget"
        if expenses <= budget
        else "Budget Exceeded"
    )

    print("Status:", status)
    print(tracker.budget.budget_status(month, expenses))


def financial_summary():
    print("\n========== FINANCIAL SUMMARY ==========")

    print("Total Income: Rs.", tracker.total_income())

    print("Total Expenses: Rs.", tracker.total_expenses())

    print("Available Balance: Rs.", tracker.available_balance())


def generate_report():
    try:
        month = input("Enter report month (YYYY-MM): ")

        datetime.strptime(month, "%Y-%m")

        result = report.generate_report(month)

        storage.save_report(result)

        print("Report saved successfully.")

    except ValueError as error:
        print("Invalid month:", error)

    except OSError as error:
        print("Unable to save report:", error)


def filter_records():
    print("\n1. Filter by Type")
    print("2. Filter by Category")
    print("3. Filter by Date")

    choice = input("Enter choice: ")

    if choice == "1":
        kind = input("Enter income or expense: ").lower()

        if kind not in ("income", "expense"):
            print("Invalid type.")
            return

        records = tracker.filter_transactions(
            transaction_type=kind
        )

    elif choice == "2":
        category = input("Enter category: ").title()

        records = tracker.filter_transactions(
            category=category
        )

    elif choice == "3":
        date = input("Enter date (YYYY-MM-DD): ")

        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date.")
            return

        records = tracker.filter_transactions(date=date)

    else:
        print("Invalid choice.")
        return

    display_records(records)


def create_profile():
    try:
        user.create_profile()
        save_profile()

    except (ValueError, OSError) as error:
        print("Error:", error)


def main():

    load_application_data()

    while True:

        print("\n" + "=" * 55)
        print("     PERSONAL EXPENSE TRACKER & BUDGET SYSTEM")
        print("=" * 55)

        print("1. Create User Profile")
        print("2. View User Profile")
        print("3. Add Income")
        print("4. Add Expense")
        print("5. View All Income Records")
        print("6. View All Expense Records")
        print("7. View All Transactions")
        print("8. Search Transaction")
        print("9. Update Transaction")
        print("10. Delete Transaction")
        print("11. Set Monthly Budget")
        print("12. View Budget Status")
        print("13. View Financial Summary")
        print("14. Generate Monthly Report")
        print("15. Filter Transactions")
        print("16. Update User Profile")
        print("17. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            create_profile()

        elif choice == "2":
            user.display_profile()

        elif choice == "3":
            add_income()

        elif choice == "4":
            add_expense()

        elif choice == "5":
            view_income()

        elif choice == "6":
            view_expenses()

        elif choice == "7":
            view_all_transactions()

        elif choice == "8":
            search_transaction()

        elif choice == "9":
            update_transaction()

        elif choice == "10":
            delete_transaction()

        elif choice == "11":
            set_budget()

        elif choice == "12":
            view_budget_status()

        elif choice == "13":
            financial_summary()

        elif choice == "14":
            generate_report()

        elif choice == "15":
            filter_records()

        elif choice == "16":
            user.update_profile()
            save_profile()

        elif choice == "17":
            print("Thank you for using PETBMS!")
            break

        else:
            print("Invalid menu selection. Try again.")


if __name__ == "__main__":
    main()

