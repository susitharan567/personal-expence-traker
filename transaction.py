
from datetime import datetime


class Transaction:
    """Stores common transaction information."""

    def __init__(self, transaction_id, amount, date, description):
        self.transaction_id = transaction_id
        self.amount = float(amount)
        self.date = date
        self.description = description

    def display(self):
        print("-" * 45)
        print("Transaction ID:", self.transaction_id)
        print("Amount: Rs.", self.amount)
        print("Date:", self.date)
        print("Description:", self.description)

    def update(self, amount=None, date=None, description=None):
        if amount is not None:
            self.amount = float(amount)

        if date is not None:
            self.date = date

        if description is not None:
            self.description = description

    def to_list(self):
        return [
            self.transaction_id,
            str(self.amount),
            self.date,
            self.description
        ]
