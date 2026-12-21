# Name: Ranjan Kumar
# Roll Number: 111125
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.1 - Helper module (billing_utils.py) for Retail Inventory & Billing System

GST_RATES = {"Grocery": 0.05, "Stationery": 0.12, "Electronics": 0.18, "Clothing": 0.12}
DEFAULT_GST = 0.18


def discount_rate(subtotal):
    """Tiered discount based on the cart subtotal."""
    if subtotal >= 5000:
        return 0.10
    if subtotal >= 2000:
        return 0.05
    if subtotal >= 1000:
        return 0.02
    return 0.0


def gst_rate(category):
    return GST_RATES.get(category, DEFAULT_GST)


def money(value):
    return f"Rs. {value:,.2f}"


def line_total(price, qty):
    return price * qty
