
import os
import csv


class FileHandler:
    """Handles saving and retrieving application data."""

    def __init__(self):
        self.folder = "data"

        os.makedirs(self.folder, exist_ok=True)

        self.files = {
            "users": "users.txt",
            "income": "income.txt",
            "expenses": "expenses.txt",
            "budget": "budget.txt",
            "reports": "reports.txt"
        }

        for filename in self.files.values():
            path = os.path.join(self.folder, filename)

            if not os.path.exists(path):
                with open(path, "w", newline="") as file:
                    pass

    def save_data(self, key, records):
        path = os.path.join(self.folder, self.files[key])

        with open(path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerows(records)

    def load_data(self, key):
        path = os.path.join(self.folder, self.files[key])

        try:
            with open(path, "r", newline="", encoding="utf-8") as file:
                return list(csv.reader(file))

        except FileNotFoundError:
            return []

    def append_data(self, key, record):
        path = os.path.join(self.folder, self.files[key])

        with open(path, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(record)

    def save_report(self, report):
        self.append_data("reports", [report])
