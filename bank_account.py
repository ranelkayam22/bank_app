import csv
import os

class BankAccount:
    def __init__(self, owner_name, title, account_number, balance, pin_code):
        self._owner_name = owner_name.capitalize()
        self._title = title.capitalize()
        self._account_number = account_number
        self._balance = float(balance)
        self._pin_code = str(pin_code)

    def check_pin(self, pin_to_check):
        try:
            return self._pin_code == pin_to_check
        except ValueError:
            return False

    def deposit(self, amount):
        if amount <= 0:
            return False, "Invalid amount. Must be greater than zero."
        self._balance += amount
        return True, f"Successfully deposited ${amount:,.2f}"

    def withdraw(self, amount):
        if amount <= 0:
            return False, "Invalid amount. Must be greater than zero."
        if amount > self._balance:
            return False, "Insufficient funds for this withdrawal."
        self._balance -= amount
        return True, f"Successfully withdrew ${amount:,.2f}"

    def get_balance(self):
        return self._balance

    def get_account_info(self):
        return f"{self._title}. {self._owner_name} (Acc: {self._account_number})"

    def get_selector_text(self):
        """Returns a short text representation for the Combobox dropdown"""
        return f"{self._owner_name} - Acc: {self._account_number}"

    def to_csv_row(self):
        """Helper to convert object data into a row format for CSV saving"""
        return [self._owner_name, self._title, self._account_number, self._balance, self._pin_code]


# --- CSV Database Helper Functions ---

FILENAME = "bank_database.csv"


def load_accounts_from_csv():
    """Reads the CSV file and returns a list of BankAccount objects.
       If the file doesn't exist, it creates it with some default accounts."""
    accounts = []

    # If the file does not exist, create it with default sample data
    if not os.path.exists(FILENAME):
        default_accounts = [
            BankAccount('Ran Elkayam', 'mr', '7653987', 1000.0, 2201),
            BankAccount('Alice Smith', 'ms', '1122334', 5450.0, 1234)
        ]
        save_accounts_to_csv(default_accounts)
        return default_accounts

    # Read from the existing CSV file
    with open(FILENAME, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        header = next(reader)  # Skip the header row
        for row in reader:
            if row:  # Ensure the row is not empty
                # row structure: [owner_name, title, account_number, balance, pin_code]
                acc = BankAccount(row[0], row[1], row[2], float(row[3]), int(row[4]))
                accounts.append(acc)
    return accounts


def save_accounts_to_csv(accounts_list):
    """Overwrites the CSV file with the updated data from the accounts list"""
    with open(FILENAME, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        # Write Header
        writer.writerow(["owner_name", "title", "account_number", "balance", "pin_code"])
        # Write Data rows
        for acc in accounts_list:
            writer.writerow(acc.to_csv_row())