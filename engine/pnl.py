class PnL:
    def __init__(self):
        self.realized = 0.0

    def unrealized(self, position, current_price: float) -> float:
        if position.quantity == 0:
            return 0.0
        return (current_price - position.avg_price) * position.quantity

    def add_realized(self, amount: float):
        self.realized += amount
