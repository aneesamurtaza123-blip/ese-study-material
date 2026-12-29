"""Task D: Splitting a bill

A group app splits a restaurant bill between friends according to how
much each person ordered. Amounts are in euros with two decimals.

Users complain that the shares sometimes add up to one or two cents more
or less than the bill, so the person who paid ends up losing money or
receiving too much.

Your job: change split_bill so that the shares are still as fair as
possible (each share close to its exact proportional value) but always
add up EXACTLY to the total. Run test_bill.py to check your solution.
"""


def split_bill(total, orders):
    """Split `total` proportionally to the values in `orders`.

    `orders` maps each person's name to the value of what they ordered.
    Returns a dict mapping each name to the amount they have to pay,
    rounded to cents.
    """
    order_sum = sum(orders.values())
    shares = {}
    for name, value in orders.items():
        shares[name] = round(total * value / order_sum, 2)
    return shares
