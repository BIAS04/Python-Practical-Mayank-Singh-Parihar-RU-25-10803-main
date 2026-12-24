# Helper module for Question 2.1

def calculate_discount(amount):
    if amount >= 5000:
        return amount * 0.15
    elif amount >= 2000:
        return amount * 0.10
    elif amount >= 1000:
        return amount * 0.05
    return 0

def calculate_bill(cart, inventory):
    subtotal = 0
    categories = set()

    for code, quantity in cart:
        item = inventory[code]
        subtotal += item["price"] * quantity
        categories.add(item["category"])

    discount = calculate_discount(subtotal)
    taxable_amount = subtotal - discount
    gst = taxable_amount * 0.18
    grand_total = taxable_amount + gst
    return subtotal, discount, gst, grand_total, categories
