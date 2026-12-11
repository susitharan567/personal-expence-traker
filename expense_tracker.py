
from datetime import datetime
from income import Income
from expense import Expense
from budget import Budget
from exceptions import InvalidTransactionError


class ExpenseTracker:
    """Coordinates the complete expense tracker."""

    def __init__(self):
        self.incomes = []
        self.expenses = []
        self.budget = Budget()

    def add_transaction(self, transaction, transaction_type):

        if transaction.amount <= 0:
            raise InvalidTransactionError(
                "Amount must be greater than zero."
            )

        if transaction_type == "income":
            self.incomes.append(transaction)

        elif transaction_type == "expense":
            self.expenses.append(transaction)

    def total_income(self):
        total = 0

        for item in self.incomes:
            total += item.amount

        return total

    def total_expenses(self, month=None):
        total = 0

        for item in self.expenses:
            if month is None or item.date[:7] == month:
                total += item.amount

        return total

    def available_balance(self):
        return self.total_income() - self.total_expenses()

    def get_monthly_records(self, transaction_type, month):

        records = (
            self.incomes if transaction_type == "income"
            else self.expenses
        )

        return [
            item for item in records
            if item.date[:7] == month
        ]

    def category_summary(self, month=None):

        summary = {}

        for item in self.expenses:

            if month is not None and item.date[:7] != month:
                continue

            if item.category not in summary:
                summary[item.category] = 0

            summary[item.category] += item.amount

        return summary

    def search_transaction(self, transaction_id):

        for item in self.incomes + self.expenses:

            if item.transaction_id == transaction_id:
                return item

        return None

    def delete_transaction(self, transaction_id):

        for records in (self.incomes, self.expenses):

            for item in records:

                if item.transaction_id == transaction_id:
                    records.remove(item)
                    return True

        return False

    def update_transaction(self, transaction_id):

        item = self.search_transaction(transaction_id)

        if item is None:
            print("Transaction not found.")
            return False

        try:
            amount = float(input("Enter new amount: "))

            if amount <= 0:
                raise InvalidTransactionError(
                    "Amount must be positive."
                )

            date = input("Enter new date (YYYY-MM-DD): ")
            datetime.strptime(date, "%Y-%m-%d")

            description = input("Enter new description: ")

            item.update(amount, date, description)

            if isinstance(item, Expense):
                category = input("Enter new category: ").title()

                if category not in Expense.CATEGORIES:
                    raise ValueError("Invalid expense category.")

                item.category = category

            elif isinstance(item, Income):
                item.source = input("Enter new source: ")

            print("Transaction updated successfully.")
            return True

        except (ValueError, InvalidTransactionError) as error:
            print("Update failed:", error)
            return False

    def filter_transactions(self, transaction_type=None,
                            category=None, date=None):

        records = self.incomes + self.expenses
        result = []

        for item in records:

            if transaction_type == "income" and not isinstance(item, Income):
                continue

            if transaction_type == "expense" and not isinstance(item, Expense):
                continue

            if category is not None:
                if not isinstance(item, Expense):
                    continue

                if item.category != category:
                    continue

            if date is not None and item.date != date:
                continue

            result.append(item)

        return result
