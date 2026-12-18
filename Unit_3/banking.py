import re

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_number, holder, opening_balance=0):
        self._account_number = account_number       # protected
        self.holder = holder
        self.__balance = opening_balance            # private
        self.history = [f"Account opened with {opening_balance}"]
        BankAccount.total_accounts += 1

    @property
    def account_number(self):
        return self._account_number

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be positive.")
            return
        self.__balance += amount
        self.history.append(f"Deposited {amount}")
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount.")
        elif amount > self.__balance:               # overdraft protection
            print("Insufficient funds! Overdraft not allowed.")
        else:
            self.__balance -= amount
            self.history.append(f"Withdrew {amount}")
            print("Withdrawal successful.")

    def transfer(self, other, amount):
        if amount <= 0 or amount > self.__balance:
            print("Transfer failed: invalid amount or insufficient funds.")
            return
        self.__balance -= amount
        other._BankAccount__balance += amount
        self.history.append(f"Transferred {amount} to {other.account_number}")
        other.history.append(f"Received {amount} from {self.account_number}")
        print("Transfer successful.")

    @classmethod
    def update_interest_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(number):
        return bool(re.fullmatch(r"AC\d{4}", number))

    def show_history(self):
        print(f"--- History for {self._account_number} ---")
        for h in self.history:
            print(" *", h)

    def __str__(self):
        return f"{self._account_number} | {self.holder} | Balance: {self.__balance}"

accounts = {}

def pick(prompt="Account number: "):
    acc = accounts.get(input(prompt).strip().upper())
    if acc is None:
        print("Account not found.")
    return acc

while True:
    print("\n===== BANK MENU =====")
    print("1.Create  2.Deposit  3.Withdraw  4.Transfer  5.Balance")
    print("6.History  7.Change interest rate  8.List accounts  9.Exit")
    ch = input("Choice: ").strip()
    try:
        if ch == "1":
            num = input("New account number (format AC1234): ").strip().upper()
            if not BankAccount.validate_account_number(num):
                print("Invalid format! Use AC followed by 4 digits.")
            elif num in accounts:
                print("Account already exists.")
            else:
                accounts[num] = BankAccount(num, input("Holder name: "), float(input("Opening balance: ")))
                print("Account created.")
        elif ch == "2":
            a = pick()
            if a: a.deposit(float(input("Amount: ")))
        elif ch == "3":
            a = pick()
            if a: a.withdraw(float(input("Amount: ")))
        elif ch == "4":
            src, dst = pick("From account: "), pick("To account: ")
            if src and dst: src.transfer(dst, float(input("Amount: ")))
        elif ch == "5":
            a = pick()
            if a: print("Balance:", a.get_balance())
        elif ch == "6":
            a = pick()
            if a: a.show_history()
        elif ch == "7":
            BankAccount.update_interest_rate(float(input("New rate %: ")))
            print("Interest rate is now", BankAccount.interest_rate, "%")
        elif ch == "8":
            for a in accounts.values():
                print(a)
            print("Total accounts:", BankAccount.total_accounts, "| Rate:", BankAccount.interest_rate, "%")
        elif ch == "9":
            break
        else:
            print("Invalid choice.")
    except ValueError:
        print("Please enter a valid number.")