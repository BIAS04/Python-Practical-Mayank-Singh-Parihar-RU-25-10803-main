# Name: [Your Name] | Roll No: [Your Roll No]
# Unit: 3 | Question: 3.1
# Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, owner, balance=0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6-12 digits.")
        self._account_number = account_number  # Protected attribute
        self.owner = owner
        self.__balance = float(balance)         # Private attribute
        self.transaction_history = []
        BankAccount.total_accounts += 1
        self.transaction_history.append(f"Account opened with Rs. {balance:.2f}")

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6 <= len(number) <= 12

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return False
        self.__balance += amount
        self.transaction_history.append(f"Deposited Rs. {amount:.2f}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False
        if amount > self.__balance:
            print("Transaction denied: insufficient balance (overdraft protection).")
            return False
        self.__balance -= amount
        self.transaction_history.append(f"Withdrew Rs. {amount:.2f}")
        return True

    def transfer(self, other_account, amount):
        if self.withdraw(amount):
            other_account.deposit(amount)
            self.transaction_history.append(
                f"Transferred Rs. {amount:.2f} to {other_account._account_number}"
            )
            other_account.transaction_history.append(
                f"Received Rs. {amount:.2f} from {self._account_number}"
            )
            return True
        return False

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = new_rate

    def get_balance(self):
        return self.__balance

    def display(self):
        print(f"Account: {self._account_number} | Owner: {self.owner} | Balance: Rs. {self.__balance:.2f}")

accounts = {}

while True:
    print("\n===== BANK MENU =====")
    print("1. Create account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Display accounts and history")
    print("6. Update bank interest rate")
    print("7. Show total accounts")
    print("0. Exit")
    choice = input("Enter choice: ").strip()

    if choice == "0":
        break
    elif choice == "1":
        number = input("Enter 6-12 digit account number: ").strip()
        if number in accounts:
            print("Account already exists.")
            continue
        owner = input("Enter account holder name: ")
        try:
            balance = float(input("Opening balance: "))
            accounts[number] = BankAccount(number, owner, balance)
            print("Account created.")
        except ValueError as error:
            print("Error:", error)
    elif choice in ("2", "3"):
        number = input("Account number: ").strip()
        if number not in accounts:
            print("Account not found.")
            continue
        try:
            amount = float(input("Amount: "))
            success = accounts[number].deposit(amount) if choice == "2" else accounts[number].withdraw(amount)
            if success:
                print("Transaction successful.")
        except ValueError:
            print("Enter a valid amount.")
    elif choice == "4":
        source = input("From account: ").strip()
        destination = input("To account: ").strip()
        if source not in accounts or destination not in accounts or source == destination:
            print("Check the account numbers.")
            continue
        try:
            amount = float(input("Transfer amount: "))
            print("Transfer successful." if accounts[source].transfer(accounts[destination], amount) else "Transfer failed.")
        except ValueError:
            print("Enter a valid amount.")
    elif choice == "5":
        for account in accounts.values():
            account.display()
            print("History:", account.transaction_history)
    elif choice == "6":
        try:
            rate = float(input("New annual interest rate (e.g. 0.05 for 5%): "))
            BankAccount.update_interest_rate(rate)
            print("Interest rate updated to", BankAccount.interest_rate)
        except ValueError as error:
            print("Error:", error)
    elif choice == "7":
        print("Total accounts created:", BankAccount.total_accounts)
    else:
        print("Invalid choice.")
