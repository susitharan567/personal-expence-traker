
class ReportGenerator:
    """Generates financial reports."""

    def __init__(self, tracker):
        self.tracker = tracker

    def generate_report(self, month):

        incomes = self.tracker.get_monthly_records(
            "income", month
        )

        expenses = self.tracker.get_monthly_records(
            "expense", month
        )

        total_income = sum(x.amount for x in incomes)
        total_expenses = sum(x.amount for x in expenses)

        balance = total_income - total_expenses

        budget = self.tracker.budget.get_budget(month)

        remaining = budget - total_expenses

        utilization = (
            total_expenses / budget * 100
            if budget > 0 else 0
        )

        print("\n========== MONTHLY FINANCIAL REPORT ==========")

        print("Month:", month)
        print("Total Income: Rs.", total_income)
        print("Total Expenses: Rs.", total_expenses)
        print("Available Balance: Rs.", balance)
        print("Monthly Budget: Rs.", budget)
        print("Remaining Budget: Rs.", remaining)
        print("Budget Utilization:", round(utilization, 2), "%")

        if not incomes and not expenses:
            print("No transactions available for this month.")

        if expenses:
            highest = max(expenses, key=lambda x: x.amount)
            lowest = min(expenses, key=lambda x: x.amount)

            print("\nHighest Expense:", highest.description)
            print("Amount: Rs.", highest.amount)

            print("\nLowest Expense:", lowest.description)
            print("Amount: Rs.", lowest.amount)

        categories = self.tracker.category_summary(month)

        print("\nCategory-wise Expenses:")

        if categories:
            for category, amount in categories.items():
                print(category, ": Rs.", amount)
        else:
            print("No expense categories available.")

        print("\nBudget Status:")
        print(
            self.tracker.budget.budget_status(
                month, total_expenses
            )
        )

        return (
            f"Month: {month}, Income: {total_income}, "
            f"Expenses: {total_expenses}, Balance: {balance}"
        )
