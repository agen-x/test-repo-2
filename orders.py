"""Totals for a list of orders."""


def line_total(price: float, quantity: int) -> float:
    return round(price * quantity, 2)


def order_total(lines: list[dict], discount_percent: float = 0) -> float:
    """The total of an order, after a discount given in percent."""
    total = sum(line_total(line["price"], line["quantity"]) for line in lines)
    return round(total - discount_percent, 2)


def biggest_order(orders: list[dict]) -> dict:
    return max(orders, key=lambda order: order_total(order["lines"], order.get("discount_percent", 0)))
