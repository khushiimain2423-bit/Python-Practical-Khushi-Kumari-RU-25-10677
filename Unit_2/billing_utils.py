GST_RATE = 0.18

def calculate_discount(subtotal):
    """Tiered discount."""
    if subtotal >= 5000:
        return subtotal * 0.15
    if subtotal >= 2000:
        return subtotal * 0.10
    if subtotal >= 1000:
        return subtotal * 0.05
    return 0.0

def calculate_gst(amount):
    return amount * GST_RATE

def format_line(name, qty, price):
    return f"{name:<20}{qty:>5}{price:>10.2f}{qty * price:>12.2f}"