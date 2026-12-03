#searcy kwon alab 3563 savings.py

from bank import BankAccount, InsufficientFundsError


class SavingsAccount(BankAccount):
    def __init__(self, account_number, owner, balance=0, interest_rate=0):
        super().__init__(account_number, owner, balance)
        self.interest_rate = interest_rate

    def apply_interest(self):
        interest = self.balance * (self.interest_rate / 100)
        self.balance += interest
        return self.balance

    def __str__(self):
        return (
            f"Account {self.account_number} - Owner: {self.owner}, "
            f"Balance: ${self.balance:.2f}, "
            f"Interest Rate: {self.interest_rate}%"
        )


if __name__ == "__main__":
    savings = SavingsAccount("67890", "Searcy", 1000, 5)

    print("Initial Savings Account:")
    print(savings)

    print("\nDepositing $500...")
    savings.deposit(500)
    print(savings)

    print("\nWithdrawing $200...")
    savings.withdraw(200)
    print(savings)

    print("\nApplying 5% interest...")
    savings.apply_interest()
    print(savings)

    print("\nAttempting to withdraw $2000...")

    try:
        savings.withdraw(2000)
    except InsufficientFundsError as error:
        print(error)

    print("\nFinal Savings Account:")
    print(savings)