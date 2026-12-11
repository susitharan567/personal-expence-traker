
from exceptions import InvalidBudgetError


class Budget:
    """Manages monthly budget information."""

    def __init__(self):
        self.monthly_budgets = {}

    def set_budget(self, month, amount):
        if amount <= 0:
            raise InvalidBudgetError(
                "Budget must be greater than zero."
            )

        self.monthly_budgets[month] = float(amount)

    def get_budget(self, month):
        return self.monthly_budgets.get(month, 0)

    def remaining_budget(self, month, expenses):
        return self.get_budget(month) - expenses

    def utilization(self, month, expenses):
        budget = self.get_budget(month)

        if budget == 0:
            return 0

        return (expenses / budget) * 100

    def budget_status(self, month, expenses):

        budget = self.get_budget(month)

        if budget == 0:
            return "No budget set"

        percentage = self.utilization(month, expenses)

        if expenses > budget:
            return "Alert: Budget exceeded!"

        elif percentage >= 80:
            return "Warning: 80% or more budget used."

        else:
            return "Good: Spending is within budget."
