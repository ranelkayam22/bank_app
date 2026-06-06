# Bank App

A simple desktop banking application built with Python and Tkinter.

## Description

This project simulates a basic digital bank system with a graphical user interface.

The application allows users to manage bank accounts, perform deposits and withdrawals, and save account data using a CSV file.

## Features

* Graphical user interface using Tkinter
* Select an active bank account
* View current account balance
* Deposit money into an account
* Withdraw money from an account
* PIN code validation
* Create a new bank account
* Save and load accounts from a CSV database

## Project Structure

```text
bank_app/
├── GUI.py
├── bank_account.py
├── bank_database.csv
└── README.md
```

## Backend

The backend is handled by the `BankAccount` class.

It stores account information such as:

* Owner name
* Title
* Account number
* Balance
* PIN code

It also includes methods for:

* Checking PIN code
* Depositing money
* Withdrawing money
* Getting balance
* Saving account data to CSV
* Loading account data from CSV

## GUI

The graphical interface is built with Tkinter.

The GUI allows the user to:

* Choose an existing bank account
* Enter a PIN code
* Enter a transaction amount
* Deposit money
* Withdraw money
* Open a new bank account

## How to Run

Make sure Python is installed on your computer.

Then run:

```bash
python GUI.py
```

## Requirements

This project uses only built-in Python libraries:

* tkinter
* csv
* os

No external packages are required.

## Future Improvements

* Add transaction history for each bank account
* Add an user to user transaction option
* Add an overdraft option up to a specific credit limit
* Improve input validation
* Add delete account option
* Add edit account details option
* Improve the GUI design

## Author

Ran Elkayam
