from enum import Enum

class OrderType(Enum):
    BUY = "BUY"
    SELL = "SELL"


class Order:
    def __init__(self, symbol: str, order_type: OrderType, quantity: int):
        self.symbol = symbol
        self.order_type = order_type
        self.quantity = quantity
