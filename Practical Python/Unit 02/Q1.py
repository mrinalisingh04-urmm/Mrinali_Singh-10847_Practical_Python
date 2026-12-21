

# Q2.1 MODULAR RETAIL INVENTORY & BILLING SYSTEM

import math
import datetime

# CUSTOM BILLING FUNCTIONS

def calculate_discount(amount):
    if amount >= 5000:
        return amount * 0.15
    elif amount >= 2000:
        return amount * 0.10
    elif amount >= 1000:
        return amount * 0.05
    else:
        return 0


def calculate_gst(amount):
    return amount * 0.18


def generate_invoice(cart, inventory):

    subtotal = 0

    print("\n========== RETAIL STORE INVOICE ==========")
    print("Date:", datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    print("------------------------------------------")

    for code, quantity in cart.items():

        item = inventory[code]
        total = item["price"] * quantity
        subtotal += total

        print(item["name"], "x", quantity, "=", total)

    discount = calculate_discount(subtotal)

    taxable_amount = subtotal - discount

    gst = calculate_gst(taxable_amount)

    grand_total = taxable_amount + gst

    print("------------------------------------------")
    print("Subtotal:", round(subtotal, 2))
    print("Discount:", round(discount, 2))
    print("GST (18%):", round(gst, 2))
    print("Grand Total:", round(grand_total, 2))
    print("==========================================")


# STORE INVENTORY

inventory = {

    "P101": {
        "name": "Laptop",
        "price": 40000,
        "stock": 5,
        "category": "Electronics"
    },

    "P102": {
        "name": "Mouse",
        "price": 500,
        "stock": 20,
        "category": "Electronics"
    },

    "P103": {
        "name": "Shoes",
        "price": 1500,
        "stock": 10,
        "category": "Fashion"
    },

    "P104": {
        "name": "Bag",
        "price": 1000,
        "stock": 8,
        "category": "Fashion"
    },

    "P105": {
        "name": "Book",
        "price": 300,
        "stock": 15,
        "category": "Education"
    }
}


# CART AND SETS

cart = {}

purchased_categories = set()

promo_items = {"P101", "P103", "P105"}


# MAIN MENU

while True:

    print("\n===== RETAIL INVENTORY & BILLING SYSTEM =====")
    print("1. Display Inventory")
    print("2. Add Item to Cart")
    print("3. View Shopping Cart")
    print("4. Generate Invoice")
    print("5. View Purchased Categories")
    print("6. Check Promotional Items")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if not choice.isdigit():
        print("Invalid input! Enter a number.")
        continue

    choice = int(choice)


    # OPTION 1: DISPLAY INVENTORY

    if choice == 1:

        print("\nAvailable Products:")

        for code, item in inventory.items():

            print("\nProduct Code:", code)
            print("Name:", item["name"])
            print("Price:", item["price"])
            print("Stock:", item["stock"])
            print("Category:", item["category"])


    # OPTION 2: ADD ITEM TO CART

    elif choice == 2:

        code = input("Enter product code: ").upper()

        if code not in inventory:
            print("Product not found!")
            continue

        quantity = input("Enter quantity: ")

        if not quantity.isdigit() or int(quantity) <= 0:
            print("Invalid quantity!")
            continue

        quantity = int(quantity)

        if quantity > inventory[code]["stock"]:
            print("Insufficient stock!")
            continue

        inventory[code]["stock"] -= quantity

        cart[code] = cart.get(code, 0) + quantity

        purchased_categories.add(
            inventory[code]["category"]
        )

        print("Product added to cart successfully!")


    # OPTION 3: VIEW CART

    elif choice == 3:

        print("\nShopping Cart:")

        if not cart:
            print("Cart is empty.")

        else:

            for code, quantity in cart.items():

                print(
                    inventory[code]["name"],
                    "Quantity:",
                    quantity
                )


    # OPTION 4: GENERATE INVOICE

    elif choice == 4:

        if not cart:
            print("Cart is empty!")
            continue

        generate_invoice(cart, inventory)

        cart.clear()
        purchased_categories.clear()

        print("Invoice generated successfully!")


    # OPTION 5: PURCHASED CATEGORIES

    elif choice == 5:

        print(
            "Unique Purchased Categories:",
            purchased_categories
        )


    # OPTION 6: PROMOTIONAL ITEMS

    elif choice == 6:

        purchased_codes = set(cart.keys())

        eligible = purchased_codes.intersection(
            promo_items
        )

        non_promotional = purchased_codes.difference(
            promo_items
        )

        print("Promotional Items:", eligible)

        print("Other Items:", non_promotional)


    # OPTION 7: EXIT

    elif choice == 7:

        print("Thank you for shopping!")
        break


    else:

        print("Invalid choice! Please select 1 to 7.")
        continue
