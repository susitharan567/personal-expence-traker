
from transaction import Transaction


class Expense(Transaction):
    """Manages expense-related transactions."""

    CATEGORIES = (
        "Food",
        "Travel",
        "Shopping",
        "Education",
        "Medical",
        "Bills",
        "Entertainment",
        "Other"
    )

    def __init__(self, transaction_id, amount, date,
                 description, category):

        super().__init__(
            transaction_id, amount, date, description
        )

        self.category = category

    def display(self):
        super().display()
        print("Expense Category:", self.category)

    def to_list(self):
        return super().to_list() + [self.category]
