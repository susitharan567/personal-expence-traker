
from transaction import Transaction


class Income(Transaction):
    """Manages income-related transactions."""

    def __init__(self, transaction_id, amount, date,
                 description, source):

        super().__init__(
            transaction_id, amount, date, description
        )

        self.source = source

    def display(self):
        super().display()
        print("Income Source:", self.source)

    def to_list(self):
        return super().to_list() + [self.source]
