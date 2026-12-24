# Name: [Your Name] | Roll No: [Your Roll No]
# Unit: 2 | Question: 2.1
# Keep billing_utils.py in the same folder as this file.

from datetime import datetime
import math
from billing_utils import calculate_bill

inventory = {
    "P101": {"name": "Notebook", "price": 60.0, "stock": 30, "category": "Stationery"},
    "P102": {"name": "Pen Pack", "price": 40.0, "stock": 25, "category": "Stationery"},
    "P103": {"name": "Water Bottle", "price": 250.0, "stock": 12, "category": "Accessories"},
    "P104": {"name": "USB Drive", "price": 500.0, "stock": 10, "category": "Electronics"},
    "P105": {"name": "Headphones", "price": 1200.0, "stock": 8, "category": "Electronics"}
}

promotional_categories = {"Electronics", "Accessories"}
cart = []

print("===== STORE INVENTORY =====")
for code, item in inventory.items():
    print(code, "-", item["name"], "| Price:", item["price"], "| Stock:", item["stock"])

while True:
    code = input("\nEnter product code (or DONE to finish): ").strip().upper()
    if code == "DONE":
        break
    if code not in inventory:
        print("Product code not found.")
        continue

    try:
        quantity = int(input("Enter quantity: "))
    except ValueError:
        print("Quantity must be a whole number.")
        continue

    if quantity <= 0:
        print("Quantity must be positive.")
    elif quantity > inventory[code]["stock"]:
        print("Not enough stock available.")
    else:
        cart.append((code, quantity))
        inventory[code]["stock"] -= quantity
        print("Added to cart.")

if not cart:
    print("Cart is empty. No invoice generated.")
else:
    subtotal, discount, gst, total, categories = calculate_bill(cart, inventory)
    matched_promotions = categories.intersection(promotional_categories)
    other_categories = categories.difference(promotional_categories)

    print("\n========== CUSTOMER INVOICE ==========")
    print("Date and time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    for code, quantity in cart:
        item = inventory[code]
        print(f"{item['name']:<18} x {quantity:<3} = Rs. {item['price'] * quantity:.2f}")
    print("--------------------------------------")
    print(f"Subtotal:             Rs. {subtotal:.2f}")
    print(f"Discount:             Rs. {discount:.2f}")
    print(f"GST (18%):            Rs. {gst:.2f}")
    print(f"Grand Total:          Rs. {total:.2f}")
    print("Purchased categories:", categories)
    print("Promotional categories purchased:", matched_promotions)
    print("Other categories:", other_categories)
    print("Rounded payable amount:", math.ceil(total))
    print("======================================")
