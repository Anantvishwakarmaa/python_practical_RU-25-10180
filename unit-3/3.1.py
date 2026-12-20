# Name: Anant Vishwakarma
# ERP: RU-25-10180
# Unit: 3
# Question: 3.1 - Multi-Account Banking Application

from datetime import datetime


class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_number, holder, opening_balance=0.0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must be exactly 6 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number
        self.holder = holder
        self.__balance = opening_balance
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    @property
    def balance(self):
        return self.__balance

    @property
    def account_number(self):
        return self._account_number

    def _log(self, kind, amount):
        self.history.append((datetime.now().strftime("%Y-%m-%d %H:%M:%S"), kind, amount, self.__balance))

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:
            raise ValueError(f"Insufficient funds! Available balance: {self.__balance:.2f}")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        if other is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)
        other.deposit(amount)
        self.history[-1] = (self.history[-1][0], f"TRANSFER OUT -> {other.account_number}", amount, self.__balance)
        other.history[-1] = (other.history[-1][0], f"TRANSFER IN <- {self.account_number}", amount, other.balance)

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        self.__balance += interest
        self._log("INTEREST", interest)

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(number):
        return isinstance(number, str) and number.isdigit() and len(number) == 6

    def show_history(self):
        print(f"\nTransaction history for {self.holder} ({self.account_number})")
        for t, kind, amt, bal in self.history:
            print(f"  {t} | {kind:<28} | {amt:>10.2f} | Balance: {bal:>10.2f}")

    def __str__(self):
        return f"[{self.account_number}] {self.holder:<12} Balance: {self.__balance:.2f}"


def find(accounts, prompt="Account number: "):
    acc = accounts.get(input(prompt).strip())
    if acc is None:
        raise ValueError("Account not found.")
    return acc


def main():
    accounts = {}
    while True:
        print("\n===== Banking Menu =====")
        print("1. Create account  2. Deposit  3. Withdraw  4. Transfer")
        print("5. Show account    6. History  7. Add interest  8. Change interest rate")
        print("9. List all accounts  0. Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                num = input("New 6-digit account number: ").strip()
                if num in accounts:
                    raise ValueError("Account already exists.")
                name = input("Holder name: ")
                bal = float(input("Opening balance: "))
                accounts[num] = BankAccount(num, name, bal)
                print("Account created.")
            elif ch == "2":
                find(accounts).deposit(float(input("Amount: ")))
                print("Deposit successful.")
            elif ch == "3":
                find(accounts).withdraw(float(input("Amount: ")))
                print("Withdrawal successful.")
            elif ch == "4":
                src = find(accounts, "From account: ")
                dst = find(accounts, "To account: ")
                src.transfer(dst, float(input("Amount: ")))
                print("Transfer successful.")
            elif ch == "5":
                print(find(accounts))
            elif ch == "6":
                find(accounts).show_history()
            elif ch == "7":
                acc = find(accounts)
                acc.add_interest()
                print(f"Interest added at {BankAccount.interest_rate}%. New balance: {acc.balance:.2f}")
            elif ch == "8":
                BankAccount.set_interest_rate(float(input("New rate (%): ")))
                print("Interest rate updated.")
            elif ch == "9":
                for a in accounts.values():
                    print(a)
                print(f"Total accounts: {BankAccount.total_accounts}")
            elif ch == "0":
                print("Thank you for banking with us!")
                break
            else:
                print("Invalid choice.")
        except ValueError as e:
            print("Error:", e)


if __name__ == "__main__":
    main()