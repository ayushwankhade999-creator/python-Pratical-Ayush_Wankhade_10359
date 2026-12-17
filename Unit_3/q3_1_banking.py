# Name: Ayush Wankhade
# Roll Number: RU-25-10359
# Unit: 3
# Question: 3.1 - Multi-Account Banking Application

from datetime import datetime


class BankAccount:
    total_accounts = 0          # class variable
    interest_rate = 4.0         # class variable (% per annum)

    def __init__(self, account_number, holder, opening_balance=0.0):
        if not BankAccount.is_valid_account_number(account_number):
            raise ValueError("Account number must be exactly 10 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number     # protected
        self.holder = holder
        self.__balance = float(opening_balance)   # private
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    # --- helpers ---
    def _log(self, kind, amount, note=""):
        self.history.append(f"{datetime.now():%Y-%m-%d %H:%M:%S} | {kind:<12} | {amount:>10.2f} | {note}")

    @property
    def account_number(self):
        return self._account_number

    def get_balance(self):
        return self.__balance

    # --- operations ---
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance:      # overdraft protection
            raise ValueError(f"Insufficient funds. Available: {self.__balance:.2f}")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history[-1] = self.history[-1].replace("WITHDRAW    ", "TRANSFER OUT") + f"to {other.account_number}"
        other.history[-1] = other.history[-1].replace("DEPOSIT     ", "TRANSFER IN ") + f"from {self.account_number}"

    def yearly_interest(self):
        return self.__balance * BankAccount.interest_rate / 100

    def __str__(self):
        return f"{self._account_number} | {self.holder:<15} | Balance: {self.__balance:,.2f}"

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

    @staticmethod
    def is_valid_account_number(number):
        return isinstance(number, str) and number.isdigit() and len(number) == 10


def find(accounts, number):
    if number not in accounts:
        raise KeyError("Account not found.")
    return accounts[number]


def main():
    accounts = {}
    menu = """
===== BANK MENU =====
1. Create account      2. Deposit        3. Withdraw
4. Transfer            5. Show accounts  6. Transaction history
7. Update interest rate 8. Yearly interest 0. Exit"""
    while True:
        print(menu)
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                num = input("10-digit account number: ")
                if num in accounts:
                    raise ValueError("Account already exists.")
                acc = BankAccount(num, input("Holder name: "), float(input("Opening balance: ")))
                accounts[num] = acc
                print("Account created.")
            elif ch == "2":
                find(accounts, input("Account no: ")).deposit(float(input("Amount: ")))
                print("Deposited.")
            elif ch == "3":
                find(accounts, input("Account no: ")).withdraw(float(input("Amount: ")))
                print("Withdrawn.")
            elif ch == "4":
                src = find(accounts, input("From account: "))
                dst = find(accounts, input("To account: "))
                src.transfer(dst, float(input("Amount: ")))
                print("Transfer complete.")
            elif ch == "5":
                for a in accounts.values():
                    print(a)
                print("Total accounts:", BankAccount.total_accounts,
                      "| Interest rate:", BankAccount.interest_rate, "%")
            elif ch == "6":
                print("\n".join(find(accounts, input("Account no: ")).history))
            elif ch == "7":
                BankAccount.set_interest_rate(float(input("New rate %: ")))
                print("Rate updated to", BankAccount.interest_rate)
            elif ch == "8":
                a = find(accounts, input("Account no: "))
                print(f"Yearly interest: {a.yearly_interest():.2f}")
            elif ch == "0":
                break
            else:
                print("Invalid choice.")
        except (ValueError, KeyError) as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
