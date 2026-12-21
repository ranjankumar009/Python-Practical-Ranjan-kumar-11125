# Name: Ranjan Kumar
# Roll Number: 111125
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.1 - Modular Retail Inventory & Billing System

import math
import datetime

import billing_utils as bu

# Inventory: nested dictionary  code -> {name, price, stock, category}
inventory = {
    "P101": {"name": "Basmati Rice 5kg", "price": 450.0, "stock": 20, "category": "Grocery"},
    "P102": {"name": "Notebook Pack", "price": 120.0, "stock": 50, "category": "Stationery"},
    "P103": {"name": "Wireless Mouse", "price": 799.0, "stock": 10, "category": "Electronics"},
    "P104": {"name": "Cotton T-Shirt", "price": 599.0, "stock": 15, "category": "Clothing"},
    "P105": {"name": "Gel Pen Box", "price": 90.0, "stock": 40, "category": "Stationery"},
    "P106": {"name": "Bluetooth Speaker", "price": 1999.0, "stock": 5, "category": "Electronics"},
}

promo_categories = {"Stationery", "Electronics"}   # set of promotional categories
cart = []                                          # list of {code, qty}


def show_inventory():
    print(f"\n{'Code':<7}{'Name':<22}{'Category':<13}{'Price':>10}{'Stock':>7}")
    for code, item in inventory.items():
        print(f"{code:<7}{item['name']:<22}{item['category']:<13}{item['price']:>10.2f}{item['stock']:>7}")


def add_to_cart():
    code = input("Enter product code: ").strip().upper()
    if code not in inventory:
        print("  Product not found.")
        return
    try:
        qty = int(input("Enter quantity: "))
    except ValueError:
        print("  Quantity must be a number.")
        return
    already = sum(c["qty"] for c in cart if c["code"] == code)
    if qty <= 0 or qty + already > inventory[code]["stock"]:
        print(f"  Invalid quantity (available stock: {inventory[code]['stock'] - already}).")
        return
    cart.append({"code": code, "qty": qty})
    print(f"  Added {qty} x {inventory[code]['name']}.")


def view_cart():
    if not cart:
        print("  Cart is empty.")
        return
    for c in cart:
        it = inventory[c["code"]]
        print(f"  {it['name']:<22} x{c['qty']:<3} {bu.money(bu.line_total(it['price'], c['qty']))}")


def checkout():
    if not cart:
        print("  Cart is empty.")
        return
    subtotal = 0.0
    gst_total = 0.0
    purchased_categories = set()
    rows = []
    for c in cart:
        it = inventory[c["code"]]
        amount = bu.line_total(it["price"], c["qty"])
        subtotal += amount
        gst_total += amount * bu.gst_rate(it["category"])
        purchased_categories.add(it["category"])
        rows.append((it["name"], c["qty"], it["price"], amount))
        it["stock"] -= c["qty"]

    rate = bu.discount_rate(subtotal)
    discount = subtotal * rate
    gst_after = gst_total * (1 - rate)           # GST on discounted value
    grand_total = math.ceil(subtotal - discount + gst_after)

    promo_hit = purchased_categories & promo_categories      # set intersection
    not_promo = purchased_categories - promo_categories      # set difference

    now = datetime.datetime.now()
    print("\n" + "=" * 56)
    print("              RETAIL STORE - TAX INVOICE")
    print(f"  Date/Time: {now.strftime('%d-%m-%Y %H:%M:%S')}")
    print("=" * 56)
    print(f"{'Item':<22}{'Qty':>4}{'Price':>11}{'Amount':>12}")
    for name, qty, price, amount in rows:
        print(f"{name:<22}{qty:>4}{price:>11.2f}{amount:>12.2f}")
    print("-" * 56)
    print(f"{'Subtotal':<38}{subtotal:>18.2f}")
    print(f"{f'Discount ({rate * 100:.0f}%)':<38}{-discount:>18.2f}")
    print(f"{'GST':<38}{gst_after:>18.2f}")
    print(f"{'GRAND TOTAL (rounded up)':<38}{grand_total:>18.2f}")
    print("=" * 56)
    print("Unique categories purchased:", sorted(purchased_categories))
    print("Promotional categories bought:", sorted(promo_hit) if promo_hit else "None")
    print("Non-promotional categories:", sorted(not_promo) if not_promo else "None")
    cart.clear()


def main():
    while True:
        print("\n1. Show inventory  2. Add to cart  3. View cart  4. Checkout  0. Exit")
        ch = input("Choice: ").strip()
        if ch == "1":
            show_inventory()
        elif ch == "2":
            add_to_cart()
        elif ch == "3":
            view_cart()
        elif ch == "4":
            checkout()
        elif ch == "0":
            print("Thank you for shopping!")
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
