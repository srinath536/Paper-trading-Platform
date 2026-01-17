class Position:
    def __init__(self, symbol: str):
        self.symbol = symbol
        self.quantity = 0
        self.avg_price = 0.0

    def buy(self, quantity: int, price: float):
        total_cost = self.avg_price * self.quantity
        new_cost = price * quantity

        self.quantity += quantity
        self.avg_price = (total_cost + new_cost) / self.quantity

    def sell(self, quantity: int):
        if quantity > self.quantity:
            raise ValueError("Not enough shares to sell")
        self.quantity -= quantity
