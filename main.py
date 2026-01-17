from engine.wallet import Wallet
from engine.position import Position
from engine.order import Order, OrderType
from engine.order_engine import OrderEngine
from engine.pnl import PnL
from market.price_feed import get_price

wallet = Wallet(100000)
position = Position("AAPL")
pnl = PnL()
engine = OrderEngine(wallet, position, pnl)

symbol = "AAPL"

while True:
    price = get_price(symbol)
    unrealized = pnl.unrealized(position, price)

    print("\n-------------------------")
    print(f"Price: {price}")
    print(f"Balance: {wallet.balance}")
    print(f"Position: {position.quantity} @ {position.avg_price}")
    print(f"Unrealized PnL: {unrealized}")
    print(f"Realized PnL: {pnl.realized}")

    action = input("buy / sell / exit: ").lower()
    if action == "exit":
        break

    qty = int(input("Quantity: "))
    order_type = OrderType.BUY if action == "buy" else OrderType.SELL
    order = Order(symbol, order_type, qty)

    engine.execute(order, price)
