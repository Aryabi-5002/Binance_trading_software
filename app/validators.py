VALID_SIDES = ["BUY", "SELL"]

VALID_ORDER_TYPES = [
    "MARKET",
    "LIMIT",
    "STOP_MARKET"
]


def validate_side(side: str):

    side = side.upper()

    if side not in VALID_SIDES:
        raise ValueError(
            f"Invalid side: {side}"
        )

    return side


def validate_order_type(order_type: str):

    order_type = order_type.upper()

    if order_type not in VALID_ORDER_TYPES:
        raise ValueError(
            f"Invalid order type: {order_type}"
        )

    return order_type


def validate_quantity(quantity: float):

    if quantity <= 0:
        raise ValueError(
            "Quantity must be > 0"
        )

    return quantity