# Name: Ranjan Kumar
# Roll Number: 111125
# Unit: 3 - Object-Oriented Programming in Python
# Question: 3.1 - Multi-Account Banking Application

from datetime import datetime


class BankAccount:
    total_accounts = 0          # class variable
    interest_rate = 3.5         # class variable (% per annum)
    MIN_BALANCE = 500.0         # overdraft protection limit

    def __init__(self, account_number, holder, opening_balance=0.0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must be exactly 10 digits.")
        if opening_balance < BankAccount.MIN_BALANCE:
            raise ValueError(f"Opening balance must be at least {BankAccount.MIN_BALANCE:.2f}.")
        self._account_number = account_number      # protected
        self.holder = holder
        self.__balance = float(opening_balance)    # private
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    # ----- helpers -----
    def _log(self, kind, amount, note=""):
        stamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.history.append(f"{stamp} | {kind:<12}| {amount:>10.2f} | Bal: {self.__balance:>10.2f} {note}")

    @property
    def account_number(self):
        return self._account_number

    @property
    def balance(self):
        return self.__balance

    # ----- operations -----
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if self.__balance - amount < BankAccount.MIN_BALANCE:
            raise ValueError(f"Overdraft protection: balance cannot fall below {BankAccount.MIN_BALANCE:.2f}.")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        if not isinstance(other, BankAccount):
            raise TypeError("Target must be a BankAccount.")
        if other is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)
        other.deposit(amount)
        self._log("TRANSFER OUT", amount, f"-> {other.account_number}")
        other._log("TRANSFER IN", amount, f"<- {self.account_number}")

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100 / 12
        self.__balance += interest
        self._log("INTEREST", interest)

    def show_history(self):
        print(f"\nStatement for {self.holder} ({self.account_number})")
        for line in self.history:
            print(" ", line)

    @classmethod
    def set_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = new_rate

    @staticmethod
    def validate_account_number(number):
        return isinstance(number, str) and number.isdigit() and len(number) == 10

    def __str__(self):
        return f"{self.account_number} | {self.holder:<15} | Balance: {self.__balance:,.2f}"


def find(accounts, number):
    acc = accounts.get(number)
    if acc is None:
        print("  Account not found.")
    return acc


def main():
    accounts = {}
    while True:
        print("\n===== BANK MENU =====")
        print("1 Create account  2 Deposit  3 Withdraw  4 Transfer")
        print("5 Statement  6 List accounts  7 Change interest rate  8 Add monthly interest  0 Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                num = input("10-digit account number: ").strip()
                if num in accounts:
                    print("  Account already exists.")
                    continue
                name = input("Holder name: ").strip()
                opening = float(input("Opening balance: "))
                accounts[num] = BankAccount(num, name, opening)
                print("  Account created.")
            elif ch in ("2", "3"):
                acc = find(accounts, input("Account number: ").strip())
                if acc:
                    amt = float(input("Amount: "))
                    acc.deposit(amt) if ch == "2" else acc.withdraw(amt)
                    print(f"  Done. New balance: {acc.balance:,.2f}")
            elif ch == "4":
                src = find(accounts, input("From account: ").strip())
                dst = find(accounts, input("To account: ").strip())
                if src and dst:
                    src.transfer(dst, float(input("Amount: ")))
                    print("  Transfer successful.")
            elif ch == "5":
                acc = find(accounts, input("Account number: ").strip())
                if acc:
                    acc.show_history()
            elif ch == "6":
                for a in accounts.values():
                    print(" ", a)
                print(f"  Total accounts: {BankAccount.total_accounts} | Interest rate: {BankAccount.interest_rate}%")
            elif ch == "7":
                BankAccount.set_interest_rate(float(input("New rate (%): ")))
                print(f"  Interest rate set to {BankAccount.interest_rate}%")
            elif ch == "8":
                acc = find(accounts, input("Account number: ").strip())
                if acc:
                    acc.add_interest()
                    print(f"  Balance after interest: {acc.balance:,.2f}")
            elif ch == "0":
                print("Thank you for banking with us!")
                break
            else:
                print("  Invalid choice.")
        except (ValueError, TypeError) as err:
            print("  Error:", err)


if __name__ == "__main__":
    main()
