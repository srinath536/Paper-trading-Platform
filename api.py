from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from engine.wallet import Wallet
from engine.position import Position
from engine.order import Order, OrderType
from engine.order_engine import OrderEngine
from engine.pnl import PnL
from market.price_feed import get_price

app = FastAPI(title="Paper Trading Backend")

# ------------------ CORS ------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ------------------ ENGINE STATE ------------------
current_symbol = {"value": "AAPL"}

wallet = Wallet(100000)
position = Position(current_symbol["value"])
pnl = PnL()
engine = OrderEngine(wallet, position, pnl)

# ------------------ MODELS ------------------
class TradeRequest(BaseModel):
    quantity: int

class SymbolRequest(BaseModel):
    symbol: str

# ------------------ ROUTES ------------------

@app.get("/")
def root():
    return {"message": "Paper Trading API is running"}

@app.get("/price")
def price():
    symbol = current_symbol["value"]
    price = get_price(symbol)
    return {"symbol": symbol, "price": price}

@app.get("/portfolio")
def portfolio():
    symbol = current_symbol["value"]
    try:
        price = get_price(symbol)
        unrealized = pnl.unrealized(position, price)
    except Exception as e:
        raise HTTPException(status_code=503, detail=str(e))

    return {
        "symbol": symbol,
        "balance": wallet.balance,
        "quantity": position.quantity,
        "avg_price": position.avg_price,
        "unrealized_pnl": unrealized,
        "realized_pnl": pnl.realized
    }

@app.post("/buy")
def buy(trade: TradeRequest):
    symbol = current_symbol["value"]
    try:
        price = get_price(symbol)
        order = Order(symbol, OrderType.BUY, trade.quantity)
        engine.execute(order, price)
        return {"status": "BUY_EXECUTED", "price": price}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/sell")
def sell(trade: TradeRequest):
    symbol = current_symbol["value"]
    try:
        price = get_price(symbol)
        order = Order(symbol, OrderType.SELL, trade.quantity)
        engine.execute(order, price)
        return {"status": "SELL_EXECUTED", "price": price}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/symbol")
def set_symbol(req: SymbolRequest):
    global position
    current_symbol["value"] = req.symbol.upper()
    position = Position(current_symbol["value"])
    return {"symbol": current_symbol["value"]}

@app.post("/reset")
def reset_portfolio():
    global wallet, position, pnl, engine
    wallet = Wallet(100000)
    position = Position(current_symbol["value"])
    pnl = PnL()
    engine = OrderEngine(wallet, position, pnl)
    return {"status": "RESET_DONE"}
