from engine.order import OrderType

class OrderEngine:
    def __init__(self, wallet, position, pnl):
        self.wallet = wallet
        self.position = position
        self.pnl = pnl

    def execute(self, order, price: float):
        if order.order_type == OrderType.BUY:
            cost = order.quantity * price
            self.wallet.debit(cost)
            self.position.buy(order.quantity, price)

        elif order.order_type == OrderType.SELL:
            if order.quantity > self.position.quantity:
                raise ValueError("Not enough shares to sell")

            profit = (price - self.position.avg_price) * order.quantity
            self.pnl.add_realized(profit)

            self.position.sell(order.quantity)
            self.wallet.credit(order.quantity * price)
