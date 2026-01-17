class Wallet:
    def __init__(self, balance: float):
        self.balance = balance

    def can_afford(self, amount: float) -> bool:
        return self.balance >= amount

    def debit(self, amount: float):
        if not self.can_afford(amount):
            raise ValueError("Insufficient balance")
        self.balance -= amount

    def credit(self, amount: float):
        self.balance += amount
