# Lab 02 Exercise 2: Kedai Order

def calculate_discount (price, quantity):
    subtotal = price * quantity

    if subtotal >= 200:
        discount = subtotal * 0.15

    elif subtotal >= 100:
        discount = subtotal * 0.10

    elif subtotal >= 50:
        discount = subtotal * 0.05

    else:
        discount = 0

    after_discount = subtotal - discount

    return after_discount

def calculate_delivery_fee (after_discount, distance_km):
    if after_discount >= 80:
        delivery_fee = 0

    elif distance_km <= 5:
        delivery_fee = 5

    else:
        delivery_fee = 5 + (distance_km - 5) * 1.50

    total = after_discount + delivery_fee

    return total

print(f"Order 1: RM{total:.2f}")