#searcy kwon alab 3563 bank.py

class InsufficientFundsError(Exception):
    pass


class BankAccount:
    def __init__(self, account_number, owner, balance=0):
        self.account_number = account_number
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")

        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")

        if amount > self.balance:
            raise InsufficientFundsError(
                f"Insufficient funds: cannot withdraw ${amount:.2f} "
                f"from account {self.account_number}."
            )

        self.balance -= amount
        return self.balance

    def __str__(self):
        return (
            f"Account {self.account_number} - Owner: {self.owner}, "
            f"Balance: ${self.balance:.2f}"
        )


if __name__ == "__main__":
    account = BankAccount("12345", "Alice", 500)

    print("Initial Account:")
    print(account)

    print("\nDepositing $200...")
    account.deposit(200)
    print(account)

    print("\nWithdrawing $100...")
    account.withdraw(100)
    print(account)

    print("\nAttempting to withdraw $1000...")

    try:
        account.withdraw(1000)
    except InsufficientFundsError as error:
        print(error)

    print("\nFinal Account:")
    print(account)