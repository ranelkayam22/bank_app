import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from bank_account import BankAccount, load_accounts_from_csv, save_accounts_to_csv


class BankGUI:
    def __init__(self, root, accounts_list):
        self.root = root
        self.accounts = accounts_list
        self.current_account = accounts_list[0] if accounts_list else None

        self.root.title("Apex Digital Bank - Teller UI")
        self.root.geometry("450x650")
        self.root.config(bg="#f0f4f8")

        self.create_widgets()
        self.update_account_view()

    def create_widgets(self):
        # 1. Header
        self.label_header = tk.Label(
            self.root, text="APEX DIGITAL BANK", font="Helvetica 16 bold", fg="#1a365d", bg="#f0f4f8"
        )
        self.label_header.pack(pady=(15, 5))

        # 2. Account Selector Section (Combobox)
        self.label_select = tk.Label(
            self.root, text="Select Active Bank Account:", font="Arial 10 bold", fg="#4a5568", bg="#f0f4f8"
        )
        self.label_select.pack(pady=(5, 2))

        self.combo_accounts = ttk.Combobox(self.root, state="readonly", width=30, font="Arial 11")
        self.combo_accounts.pack(pady=5)
        self.combo_accounts.bind("<<ComboboxSelected>>", self.handle_account_switch)
        self.update_combobox_options()

        # 3. Welcome / Active Account Details
        self.label_welcome = tk.Label(self.root, text="", font="Arial 11 italic", fg="#4a5568", bg="#f0f4f8")
        self.label_welcome.pack(pady=5)

        # 4. Balance Frame Display
        self.frame_balance = tk.Frame(self.root, bg="#ffffff", bd=2, relief=tk.GROOVE, padx=20, pady=10)
        self.frame_balance.pack(pady=5)

        self.label_balance_title = tk.Label(
            self.frame_balance, text="Current Available Balance", font="Arial 10 bold", fg="#718096", bg="#ffffff"
        )
        self.label_balance_title.pack()

        self.label_balance = tk.Label(self.frame_balance, text="", font="Arial 22 bold", fg="#2f855a", bg="#ffffff")
        self.label_balance.pack(pady=2)

        # 5. Transaction Section (PIN & Amount)
        self.label_pin = tk.Label(self.root, text="Enter 4-Digit PIN:", font="Arial 10 bold", fg="#4a5568",
                                  bg="#f0f4f8")
        self.label_pin.pack(pady=(5, 2))
        self.entry_pin = tk.Entry(self.root, font="Arial 11", width=10, justify=tk.CENTER, show="*")
        self.entry_pin.pack(pady=2)

        self.label_amount = tk.Label(self.root, text="Enter Amount ($):", font="Arial 10 bold", fg="#4a5568",
                                     bg="#f0f4f8")
        self.label_amount.pack(pady=(5, 2))
        self.entry_amount = tk.Entry(self.root, font="Arial 12", width=15, justify=tk.CENTER)
        self.entry_amount.pack(pady=2)

        # 6. Action Buttons Grid
        self.frame_buttons = tk.Frame(self.root, bg="#f0f4f8")
        self.frame_buttons.pack(pady=10)

        self.btn_deposit = tk.Button(
            self.frame_buttons, text="Deposit", font="Arial 11 bold", bg="#48bb78", fg="white", width=10,
            command=self.handle_deposit
        )
        self.btn_deposit.grid(row=0, column=0, padx=10)

        self.btn_withdraw = tk.Button(
            self.frame_buttons, text="Withdraw", font="Arial 11 bold", bg="#e53e3e", fg="white", width=10,
            command=self.handle_withdraw
        )
        self.btn_withdraw.grid(row=0, column=1, padx=10)

        # 7. NEW ACCOUNT REGISTRATION SECTION (LabelFrame)
        self.frame_register = tk.LabelFrame(
            self.root, text=" Open New Bank Account ", font="Arial 10 bold", fg="#1a365d", bg="#f0f4f8", bd=2,
            relief=tk.SOLID
        )
        self.frame_register.pack(pady=15, fill="x", padx=20)

        tk.Label(self.frame_register, text="Title (Mr/Ms):", bg="#f0f4f8").grid(row=0, column=0, sticky="w", padx=5,
                                                                                pady=2)
        self.entry_new_title = tk.Entry(self.frame_register, width=10)
        self.entry_new_title.grid(row=0, column=1, sticky="w", padx=5, pady=2)

        tk.Label(self.frame_register, text="Full Name:", bg="#f0f4f8").grid(row=1, column=0, sticky="w", padx=5, pady=2)
        self.entry_new_name = tk.Entry(self.frame_register, width=25)
        self.entry_new_name.grid(row=1, column=1, sticky="w", padx=5, pady=2)

        tk.Label(self.frame_register, text="Account Number:", bg="#f0f4f8").grid(row=2, column=0, sticky="w", padx=5,
                                                                                 pady=2)
        self.entry_new_number = tk.Entry(self.frame_register, width=25)
        self.entry_new_number.grid(row=2, column=1, sticky="w", padx=5, pady=2)

        tk.Label(self.frame_register, text="Initial Deposit ($):", bg="#f0f4f8").grid(row=3, column=0, sticky="w",
                                                                                      padx=5, pady=2)
        self.entry_new_deposit = tk.Entry(self.frame_register, width=15)
        self.entry_new_deposit.grid(row=3, column=1, sticky="w", padx=5, pady=2)

        tk.Label(self.frame_register, text="Set 4-Digit PIN:", bg="#f0f4f8").grid(row=4, column=0, sticky="w", padx=5,
                                                                                  pady=2)
        self.entry_new_pin = tk.Entry(self.frame_register, width=10, show="*")
        self.entry_new_pin.grid(row=4, column=1, sticky="w", padx=5, pady=2)

        self.btn_create = tk.Button(
            self.frame_register, text="Create Account", font="Arial 10 bold", bg="#3182ce", fg="white",
            command=self.handle_create_account
        )
        self.btn_create.grid(row=5, column=0, columnspan=2, pady=10)

    def update_combobox_options(self):
        dropdown_options = [acc.get_selector_text() for acc in self.accounts]
        self.combo_accounts['values'] = dropdown_options
        if self.current_account and self.current_account in self.accounts:
            current_index = self.accounts.index(self.current_account)
            self.combo_accounts.current(current_index)

    def update_account_view(self):
        if self.current_account:
            self.label_welcome.config(text=self.current_account.get_account_info())
            current_bal = self.current_account.get_balance()
            self.label_balance.config(text=f"${current_bal:,.2f}")

    def handle_account_switch(self, event):
        selected_index = self.combo_accounts.current()
        if selected_index != -1:
            self.current_account = self.accounts[selected_index]
            self.update_account_view()
            self.clear_entries()

    def handle_create_account(self):
        title = self.entry_new_title.get().strip()
        name = self.entry_new_name.get().strip()
        acc_num = self.entry_new_number.get().strip()
        deposit_str = self.entry_new_deposit.get().strip()
        pin_str = self.entry_new_pin.get().strip()

        if not (title and name and acc_num and deposit_str and pin_str):
            messagebox.showerror("Registration Error", "All fields are required to open a new account.")
            return

        try:
            initial_deposit = float(deposit_str)
            if initial_deposit < 0:
                messagebox.showerror("Registration Error", "Initial deposit cannot be negative.")
                return

            # --- UPDATED: Validation for string-based PIN with leading zeros ---
            if len(pin_str) != 4 or not pin_str.isdigit():
                messagebox.showerror("Registration Error", "PIN code must be exactly 4 digits.")
                return
        except ValueError:
            messagebox.showerror("Registration Error", "Initial deposit must be a valid number.")
            return

        new_account = BankAccount(name, title, acc_num, initial_deposit, pin_str)
        self.accounts.append(new_account)
        save_accounts_to_csv(self.accounts)

        self.current_account = new_account
        self.update_combobox_options()
        self.update_account_view()

        self.entry_new_title.delete(0, tk.END)
        self.entry_new_name.delete(0, tk.END)
        self.entry_new_number.delete(0, tk.END)
        self.entry_new_deposit.delete(0, tk.END)
        self.entry_new_pin.delete(0, tk.END)

        messagebox.showinfo("Account Created", f"Welcome aboard!\nAccount for {name} has been successfully opened.")

    def validate_inputs(self):
        if not self.current_account:
            return None
        provided_pin = self.entry_pin.get()
        if not self.current_account.check_pin(provided_pin):
            messagebox.showerror("Security Error", "Incorrect or invalid PIN code entered.")
            return None
        try:
            amount = float(self.entry_amount.get())
            return amount
        except ValueError:
            messagebox.showerror("Input Error", "Please enter a valid numeric transaction amount.")
            return None

    def clear_entries(self):
        self.entry_amount.delete(0, tk.END)
        self.entry_pin.delete(0, tk.END)

    def handle_deposit(self):
        amount = self.validate_inputs()
        if amount is not None:
            success, message = self.current_account.deposit(amount)
            if success:
                save_accounts_to_csv(self.accounts)
                self.update_account_view()
                self.clear_entries()
                messagebox.showinfo("Transaction Success", message)
            else:
                messagebox.showerror("Transaction Failed", message)

    def handle_withdraw(self):
        amount = self.validate_inputs()
        if amount is not None:
            success, message = self.current_account.withdraw(amount)
            if success:
                save_accounts_to_csv(self.accounts)
                self.update_account_view()
                self.clear_entries()
                messagebox.showinfo("Transaction Success", message)
            else:
                messagebox.showerror("Transaction Failed", message)


if __name__ == "__main__":
    loaded_users = load_accounts_from_csv()
    root_window = tk.Tk()
    app = BankGUI(root_window, loaded_users)
    root_window.mainloop()