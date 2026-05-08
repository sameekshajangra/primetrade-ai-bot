import re

def validate_symbol(symbol: str):
    """Validates if the symbol looks like a Binance symbol (e.g., BTCUSDT)."""
    if not re.match(r'^[A-Z0-9]{3,12}$', symbol):
        raise ValueError(f"Invalid symbol format: {symbol}")
    return symbol.upper()

def validate_side(side: str):
    """Validates side is BUY or SELL."""
    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise ValueError(f"Invalid side: {side}. Must be BUY or SELL.")
    return side

def validate_order_type(order_type: str):
    """Validates order type is MARKET or LIMIT."""
    order_type = order_type.upper()
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError(f"Invalid order type: {order_type}. Must be MARKET or LIMIT.")
    return order_type

def validate_quantity(quantity: str):
    """Validates quantity is a positive float."""
    try:
        qty = float(quantity)
        if qty <= 0:
            raise ValueError("Quantity must be greater than zero.")
        return qty
    except ValueError:
        raise ValueError(f"Invalid quantity: {quantity}. Must be a number.")

def validate_price(price: str, order_type: str):
    """Validates price if order type is LIMIT."""
    if order_type == "LIMIT":
        if not price:
            raise ValueError("Price is required for LIMIT orders.")
        try:
            p = float(price)
            if p <= 0:
                raise ValueError("Price must be greater than zero.")
            return p
        except ValueError:
            raise ValueError(f"Invalid price: {price}. Must be a number.")
    return None
