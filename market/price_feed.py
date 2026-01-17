import time
import yfinance as yf

_price_cache = {}
CACHE_TTL = 5  # seconds


def get_price(symbol: str) -> float:
    now = time.time()

    # 1️⃣ Return cached price if valid
    if symbol in _price_cache:
        price, ts = _price_cache[symbol]
        if now - ts < CACHE_TTL:
            return price

    # 2️⃣ Try fetching fresh price
    try:
        ticker = yf.Ticker(symbol)

        # SAFER than ticker.info["currentPrice"]
        data = ticker.history(period="1d", interval="1m")

        if data.empty:
            raise ValueError("No market data returned")

        price = float(data["Close"].iloc[-1])

    except Exception as e:
        # 3️⃣ Fallback if Yahoo fails
        if symbol in _price_cache:
            return _price_cache[symbol][0]

        raise RuntimeError(f"Market data unavailable: {e}")

    # 4️⃣ Cache and return
    _price_cache[symbol] = (price, now)
    return price
