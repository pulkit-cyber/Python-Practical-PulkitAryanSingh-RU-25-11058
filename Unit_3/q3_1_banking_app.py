# Name        : Pulkit Aryan Singh
# Roll Number : RU-25-11058
# Unit        : 3
# Question    : 3.1 - Multi-Account Banking Application

import math


class BankAccount:
    total_accounts = 0          # class variables, shared by all accounts
    interest_rate = 4.0         # percent per year

    def __init__(self, account_number, holder, opening_balance=0):
        if not BankAccount.is_valid_account_number(account_number):
            raise ValueError("Account number must be exactly 6 digits.")
        if not holder:
            raise ValueError("Holder name cannot be empty.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number       # protected
        self.holder = holder
        self.__balance = round(opening_balance, 2)  # private
        self.history = [f"Account opened with Rs. {self.__balance:.2f}"]
        BankAccount.total_accounts += 1

    @property
    def account_number(self):
        return self._account_number

    @property
    def balance(self):
        return self.__balance

    @staticmethod
    def is_valid_account_number(number):
        return len(number) == 6 and number.isdigit()

    @staticmethod
    def check_amount(amount):
        if round(amount, 2) <= 0:
            raise ValueError("Amount must be greater than zero.")

    @classmethod
    def update_interest_rate(cls, new_rate):
        if not 0 <= new_rate <= 20:
            raise ValueError("Interest rate must be between 0 and 20.")
        cls.interest_rate = new_rate

    def deposit(self, amount):
        self.check_amount(amount)
        self.__balance = round(self.__balance + amount, 2)
        self.history.append(f"Deposit    +{amount:.2f}  balance {self.__balance:.2f}")

    def withdraw(self, amount):
        self.check_amount(amount)
        if round(amount, 2) > self.__balance:       # overdraft protection
            raise ValueError(f"Insufficient balance. Available: Rs. {self.__balance:.2f}")
        self.__balance = round(self.__balance - amount, 2)
        self.history.append(f"Withdrawal -{amount:.2f}  balance {self.__balance:.2f}")

    def transfer(self, other, amount):
        if other is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)       # fails here if balance is too low
        other.deposit(amount)
        self.history.append(f"Transferred {amount:.2f} to account {other.account_number}")
        other.history.append(f"Received {amount:.2f} from account {self.account_number}")

    def yearly_interest(self):
        return self.__balance * BankAccount.interest_rate / 100

    def __str__(self):
        return f"{self._account_number}  {self.holder:<20} Rs. {self.__balance:,.2f}"


accounts = {}       # account number -> BankAccount object


def read_amount(prompt):
    try:
        value = float(input(prompt))
    except ValueError:
        raise ValueError("Please enter a valid number.") from None
    if not math.isfinite(value):
        raise ValueError("Please enter a valid number.")
    return value


def find_account(prompt="Account number: "):
    number = input(prompt).strip()
    if number not in accounts:
        raise ValueError("Account not found.")
    return accounts[number]


while True:
    print("\n===== BANK MENU =====")
    print("1. Create account       2. Deposit")
    print("3. Withdraw             4. Transfer")
    print("5. Account details      6. List all accounts")
    print("7. Update interest rate 0. Exit")
    choice = input("Enter your choice: ").strip()

    try:
        if choice == "1":
            number = input("New account number (6 digits): ").strip()
            if number in accounts:
                raise ValueError("This account number already exists.")
            holder = input("Holder name: ").strip()
            opening = read_amount("Opening balance: ")
            accounts[number] = BankAccount(number, holder, opening)
            print("Account created.")
        elif choice == "2":
            account = find_account()
            account.deposit(read_amount("Amount to deposit: "))
            print(f"New balance: Rs. {account.balance:,.2f}")
        elif choice == "3":
            account = find_account()
            account.withdraw(read_amount("Amount to withdraw: "))
            print(f"New balance: Rs. {account.balance:,.2f}")
        elif choice == "4":
            source = find_account("From account: ")
            target = find_account("To account: ")
            source.transfer(target, read_amount("Amount to transfer: "))
            print("Transfer successful.")
        elif choice == "5":
            account = find_account()
            print(account)
            print(f"Interest for one year at {BankAccount.interest_rate}%: "
                  f"Rs. {account.yearly_interest():,.2f}")
            print("Transaction history:")
            for entry in account.history:
                print("  -", entry)
        elif choice == "6":
            print("Total accounts:", BankAccount.total_accounts)
            for account in accounts.values():
                print(account)
        elif choice == "7":
            BankAccount.update_interest_rate(read_amount("New interest rate (%): "))
            print(f"Interest rate is now {BankAccount.interest_rate}%")
        elif choice == "0":
            print("Thank you for banking with us.")
            break
        else:
            print("Invalid choice.")
    except ValueError as error:
        print("Error:", error)
