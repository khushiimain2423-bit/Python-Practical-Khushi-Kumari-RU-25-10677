import math
import datetime
import billing_utils as bu

inventory = {
    "P101": {"name": "Laptop",     "price": 45000.0, "stock": 5,  "category": "Electronics"},
    "P102": {"name": "Mouse",      "price": 500.0,   "stock": 50, "category": "Electronics"},
    "P103": {"name": "Notebook",   "price": 60.0,    "stock": 200, "category": "Stationery"},
    "P104": {"name": "Pen",        "price": 10.0,    "stock": 500, "category": "Stationery"},
    "P105": {"name": "Biscuits",   "price": 30.0,    "stock": 100, "category": "Grocery"},
}
promo_categories = {"Stationery", "Clothing"}
cart = []                                       # list of (code, qty)

while True:
    print("\n1. Show inventory  2. Add to cart  3. Checkout  4. Exit")
    ch = input("Choice: ").strip()
    if ch == "1":
        print(f"{'Code':<7}{'Name':<12}{'Price':>10}{'Stock':>7}  Category")
        for code, d in inventory.items():
            print(f"{code:<7}{d['name']:<12}{d['price']:>10.2f}{d['stock']:>7}  {d['category']}")
    elif ch == "2":
        code = input("Product code: ").strip().upper()
        if code not in inventory:
            print("Invalid code.")
            continue
        try:
            qty = int(input("Quantity: "))
        except ValueError:
            print("Enter a valid number.")
            continue
        if qty <= 0 or qty > inventory[code]["stock"]:
            print("Invalid quantity / insufficient stock.")
            continue
        cart.append((code, qty))
        inventory[code]["stock"] -= qty
        print("Added to cart.")
    elif ch == "3":
        if not cart:
            print("Cart is empty.")
            continue
        subtotal = 0
        categories = set()
        print("\n" + "=" * 47)
        print("            RETAIL INVOICE")
        print("Date:", datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
        print("=" * 47)
        print(f"{'Item':<20}{'Qty':>5}{'Price':>10}{'Amount':>12}")
        for code, qty in cart:
            item = inventory[code]
            print(bu.format_line(item["name"], qty, item["price"]))
            subtotal += qty * item["price"]
            categories.add(item["category"])
        discount = bu.calculate_discount(subtotal)
        taxable = subtotal - discount
        gst = bu.calculate_gst(taxable)
        total = math.ceil(taxable + gst)
        print("-" * 47)
        print(f"{'Subtotal':<35}{subtotal:>12.2f}")
        print(f"{'Discount':<35}{-discount:>12.2f}")
        print(f"{'GST (18%)':<35}{gst:>12.2f}")
        print(f"{'GRAND TOTAL (rounded up)':<35}{total:>12}")
        print("=" * 47)
        print("Unique categories purchased:", categories)
        print("Promo categories matched   :", categories & promo_categories or "None")
        print("Promo not purchased        :", promo_categories - categories)
        cart.clear()
    elif ch == "4":
        break
    else:
        print("Invalid choice.")