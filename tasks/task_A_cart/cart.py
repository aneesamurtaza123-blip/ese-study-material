"""Task A: Shop checkout

A small online shop computes the total price of each customer's order.
Customers report that their totals are sometimes far too high, although
every single item price is correct.

Your job: find out what goes wrong and fix it, so that every customer
pays exactly for the items in their own order.
Run test_cart.py to check your solution.
"""


def add_item(name, price, qty=1, cart=[]):
    """Add an item to a cart and return the cart."""
    cart.append({"name": name, "price": price, "qty": qty})
    return cart


def cart_total(cart):
    """Return the total price of all items in the cart, in euros."""
    total = 0.0
    for item in cart:
        total += item["price"] * item["qty"]
    return round(total, 2)


def checkout(order_lines):
    """Build a cart from (name, price, qty) tuples and return its total."""
    cart = None
    for name, price, qty in order_lines:
        cart = add_item(name, price, qty)
    if cart is None:
        return 0.0
    return cart_total(cart)
