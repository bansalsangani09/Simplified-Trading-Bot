def validate_symbol(symbol: str) -> str:
    symbol = symbol.upper().strip()
    if not symbol.isalnum():
        raise ValueError(f"Invalid symbol format: {symbol}. Must be alphanumeric.")
    return symbol

def validate_side(side: str) -> str:
    side = side.upper().strip()
    valid_sides = ["BUY", "SELL"]
    if side not in valid_sides:
        raise ValueError(f"Invalid side: {side}. Must be one of {valid_sides}.")
    return side

def validate_order_type(order_type: str) -> str:
    order_type = order_type.upper().strip()
    valid_types = ["MARKET", "LIMIT", "STOP_MARKET", "STOP"]
    if order_type not in valid_types:
        raise ValueError(f"Invalid order type: {order_type}. Must be one of {valid_types}.")
    return order_type

def validate_quantity(quantity: float) -> float:
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0.")
    return quantity

def validate_price(price: float, order_type: str) -> float:
    if order_type in ["LIMIT", "STOP"] and (price is None or price <= 0):
        raise ValueError(f"Price must be provided and greater than 0 for {order_type} orders.")
    return price
