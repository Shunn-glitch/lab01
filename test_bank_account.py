class BankAccount:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        
        self._owner = owner
        self._balance = balance

    def get_balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must not be zero or negative.")

        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must not be zero or negative.")

        if amount > self._balance:
            raise ValueError("Insufficient funds for withdrawal.")

        self._balance -= amount

    def __str__(self):
        return f"{self._owner}: {self._balance:.2f}"

if __name__ == "__main__":
    print("BankAccount starter. Run: python test_bank_account.py")
            
        