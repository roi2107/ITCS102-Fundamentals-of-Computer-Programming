# ==========================================
# ROI'S KARINDERYA: RESTAURANT ORDERING SYSTEM
# Python Interactive Menu Program
# ==========================================

# FOOD MENU
menu = {
    "Breakfast": {
        "Tapsilog": 120,
        "Longsilog": 100,
        "Tocilog": 110,
        "Hotsilog": 85
    },
    "Main Meals": {
        "Chicken Adobo": 130,
        "Pork Sisig": 150,
        "Fried Chicken": 125,
        "Pork Sinigang": 140
    },
    "Snacks": {
        "Burger": 80,
        "Fries": 60,
        "Club Sandwich": 95,
        "Nachos": 75
    },
    "Desserts": {
        "Halo-Halo": 85,
        "Ice Cream": 50,
        "Leche Flan": 65
    },
    "Beverages": {
        "Iced Tea": 35,
        "Iced Coffee": 50,
        "Soft Drinks": 30,
        "Bottled Water": 20
    }
}

# GLOBAL VARIABLES
cart = []
order_history = []
customer = {
    "name": "",
    "contact": "",
    "order_type": ""
}

discount = 0
discount_name = "None"
last_receipt = None


# ==========================================
# HELPER FUNCTION
# ==========================================

def get_number(message, minimum=0):
    while True:
        try:
            number = int(input(message))
            if number >= minimum:
                return number
            print("Please enter a valid number.")
        except ValueError:
            print("Invalid input! Please enter a number.")


def pause():
    input("\nPress Enter to continue...")


# ==========================================
# 1. CUSTOMER INFORMATION
# ==========================================

def customer_information():
    print("\n========== CUSTOMER INFORMATION ==========")

    customer["name"] = input("Enter customer name: ").strip()
    customer["contact"] = input("Enter contact number: ").strip()

    while True:
        print("\nOrder Type:")
        print("[1] Dine-in")
        print("[2] Takeout")

        choice = input("Choose order type: ")

        if choice == "1":
            customer["order_type"] = "Dine-in"
            break
        elif choice == "2":
            customer["order_type"] = "Takeout"
            break
        else:
            print("Invalid choice!")

    print("\nCustomer information saved!")
    print("Name:", customer["name"])
    print("Order Type:", customer["order_type"])

    pause()


# ==========================================
# 2. VIEW FOOD MENU
# ==========================================

def view_menu():
    print("\n============== FOOD MENU ==============")

    for category, items in menu.items():
        print(f"\n--- {category.upper()} ---")

        for item, price in items.items():
            print(f"{item:<22} PHP {price:.2f}")

    print("\n=======================================")
    pause()


# ==========================================
# 3. PLACE AN ORDER
# ==========================================

def place_order():
    global cart

    while True:
        categories = list(menu.keys())

        print("\n========== SELECT CATEGORY ==========")

        for i, category in enumerate(categories, 1):
            print(f"[{i}] {category}")

        print("[0] Back to Main Menu")

        choice = get_number("Enter category: ")

        if choice == 0:
            break

        if choice > len(categories):
            print("Invalid category!")
            continue

        selected_category = categories[choice - 1]
        items = list(menu[selected_category].items())

        print(f"\n========== {selected_category.upper()} ==========")

        for i, (name, price) in enumerate(items, 1):
            print(f"[{i}] {name} - PHP {price:.2f}")

        print("[0] Back")

        item_choice = get_number("Select food item: ")

        if item_choice == 0:
            continue

        if item_choice > len(items):
            print("Invalid item!")
            continue

        item_name, item_price = items[item_choice - 1]

        quantity = get_number("Enter quantity: ", 1)

        # Check if item already exists in cart
        found = False

        for item in cart:
            if item["name"] == item_name:
                item["quantity"] += quantity
                found = True
                break

        if not found:
            cart.append({
                "name": item_name,
                "price": item_price,
                "quantity": quantity
            })

        print(f"\n{quantity} x {item_name} added to cart!")
        print("[1] Continue Ordering")
        print("[0] Return to Main Menu")

        again = input("Your choice: ")

        if again != "1":
            break


# ==========================================
# 4. MANAGE SHOPPING CART
# ==========================================

def view_cart():
    print("\n============== SHOPPING CART ==============")

    if not cart:
        print("Your cart is empty.")
        pause()
        return

    total = 0

    for i, item in enumerate(cart, 1):
        subtotal = item["price"] * item["quantity"]
        total += subtotal

        print(f"\n[{i}] {item['name']}")
        print(f"    Quantity: {item['quantity']}")
        print(f"    Price: PHP {item['price']:.2f}")
        print(f"    Subtotal: PHP {subtotal:.2f}")

    print("\n-------------------------------------------")
    print(f"TOTAL: PHP {total:.2f}")

    pause()


def manage_cart():
    while True:
        print("\n========== MANAGE CART ==========")
        print("[1] View Cart")
        print("[2] Update Quantity")
        print("[0] Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            view_cart()

        elif choice == "2":
            update_quantity()

        elif choice == "0":
            break

        else:
            print("Invalid choice!")


def update_quantity():
    if not cart:
        print("\nYour cart is empty.")
        return

    view_cart()

    choice = get_number("Select item number to update: ", 1)

    if choice > len(cart):
        print("Invalid item number!")
        return

    new_quantity = get_number("Enter new quantity (0 to cancel item): ")

    if new_quantity == 0:
        cart.pop(choice - 1)
        print("Item removed from cart.")
    else:
        cart[choice - 1]["quantity"] = new_quantity
        print("Quantity updated successfully!")


# ==========================================
# 5. REMOVE AN ORDER
# ==========================================

def remove_order():
    if not cart:
        print("\nYour cart is empty.")
        pause()
        return

    print("\n========== REMOVE AN ORDER ==========")

    for i, item in enumerate(cart, 1):
        print(f"[{i}] {item['name']} - Quantity: {item['quantity']}")

    print("[0] Cancel")

    choice = get_number("Select item to remove: ")

    if choice == 0:
        return

    if choice > len(cart):
        print("Invalid selection!")
        return

    removed = cart.pop(choice - 1)

    print(f"{removed['name']} successfully removed!")

    pause()


# ==========================================
# 6. CALCULATE TOTAL BILL
# ==========================================

def calculate_bill():
    subtotal = sum(
        item["price"] * item["quantity"]
        for item in cart
    )

    discount_amount = subtotal * discount
    total = subtotal - discount_amount

    print("\n========== BILL SUMMARY ==========")
    print(f"Subtotal: PHP {subtotal:.2f}")
    print(f"Discount ({discount_name}): PHP {discount_amount:.2f}")
    print("----------------------------------")
    print(f"TOTAL: PHP {total:.2f}")

    pause()


# ==========================================
# 7. APPLY DISCOUNT
# ==========================================

def apply_discount():
    global discount, discount_name

    print("\n========== DISCOUNT OPTIONS ==========")
    print("[1] Student Discount - 10%")
    print("[2] Senior Citizen Discount - 10%")
    print("[3] Promotional Discount - 5%")
    print("[4] No Discount")

    choice = input("Select discount: ")

    if choice == "1":
        discount = 0.10
        discount_name = "Student Discount"

    elif choice == "2":
        discount = 0.10
        discount_name = "Senior Citizen Discount"

    elif choice == "3":
        discount = 0.05
        discount_name = "Promotional Discount"

    elif choice == "4":
        discount = 0
        discount_name = "None"

    else:
        print("Invalid choice!")
        return

    print(f"\n{discount_name} selected successfully!")
    pause()


# ==========================================
# 8. PAYMENT SECTION
# ==========================================

def payment_section():
    global last_receipt

    if not cart:
        print("\nYour cart is empty!")
        pause()
        return

    if not customer["name"]:
        print("\nPlease enter customer information first!")
        pause()
        return

    subtotal = sum(
        item["price"] * item["quantity"]
        for item in cart
    )

    discount_amount = subtotal * discount
    total = subtotal - discount_amount

    print("\n========== PAYMENT SECTION ==========")
    print(f"Subtotal: PHP {subtotal:.2f}")
    print(f"Discount: PHP {discount_amount:.2f}")
    print(f"Amount to Pay: PHP {total:.2f}")

    print("\nPayment Method:")
    print("[1] Cash")

    choice = input("Choose payment method: ")

    if choice != "1":
        print("Invalid payment method!")
        pause()
        return

    cash = get_cash_payment(total)

    if cash is None:
        return

    change = cash - total

    print("\nPayment Successful!")
    print(f"Cash Received: PHP {cash:.2f}")
    print(f"Change: PHP {change:.2f}")

    # Save completed order
    last_receipt = {
        "customer": customer.copy(),
        "items": [item.copy() for item in cart],
        "subtotal": subtotal,
        "discount_name": discount_name,
        "discount_amount": discount_amount,
        "total": total,
        "cash": cash,
        "change": change
    }

    order_history.append(last_receipt.copy())

    print("\nYour order has been recorded!")

    cart.clear()

    # Reset discount after successful payment
    reset_discount()

    pause()


def get_cash_payment(total):
    while True:
        try:
            cash = float(input("\nEnter cash amount: PHP "))

            if cash < 0:
                print("Invalid amount!")
            elif cash < total:
                print("Insufficient payment! Please enter a higher amount.")
            else:
                return cash

        except ValueError:
            print("Invalid input! Enter a valid amount.")


def reset_discount():
    global discount, discount_name

    discount = 0
    discount_name = "None"


# ==========================================
# 9. GENERATE RECEIPT
# ==========================================

def generate_receipt():
    if last_receipt is None:
        print("\nNo completed transaction available.")
        pause()
        return

    receipt = last_receipt

    print("\n")
    print("=" * 42)
    print("             ROI'S KARINDERYA")
    print("               ORDER RECEIPT")
    print("=" * 42)

    print("Customer:", receipt["customer"]["name"])
    print("Contact:", receipt["customer"]["contact"])
    print("Order Type:", receipt["customer"]["order_type"])

    print("-" * 42)
    print(f"{'ITEM':<19}{'QTY':>4}{'TOTAL':>15}")
    print("-" * 42)

    for item in receipt["items"]:
        item_total = item["price"] * item["quantity"]

        print(
            f"{item['name']:<19}"
            f"{item['quantity']:>4}"
            f"{item_total:>15.2f}"
        )

    print("-" * 42)

    print(f"Subtotal: PHP {receipt['subtotal']:.2f}")
    print(f"Discount: PHP {receipt['discount_amount']:.2f}")
    print(f"Total: PHP {receipt['total']:.2f}")
    print(f"Cash: PHP {receipt['cash']:.2f}")
    print(f"Change: PHP {receipt['change']:.2f}")

    print("=" * 42)
    print("       THANK YOU FOR ORDERING!")
    print("=" * 42)

    pause()


# ==========================================
# 10. ORDER HISTORY
# ==========================================

def view_order_history():
    print("\n========== ORDER HISTORY ==========")

    if not order_history:
        print("No previous orders found.")
        pause()
        return

    for i, order in enumerate(order_history, 1):
        print(f"\nOrder #{i}")
        print("Customer:", order["customer"]["name"])
        print("Order Type:", order["customer"]["order_type"])
        print(f"Total: PHP {order['total']:.2f}")

    print("\n[1] View Order Details")
    print("[0] Back")

    choice = input("Enter choice: ")

    if choice == "1":
        number = get_number("Enter order number: ", 1)

        if number <= len(order_history):
            order = order_history[number - 1]

            print("\n========== ORDER DETAILS ==========")

            for item in order["items"]:
                print(
                    f"{item['name']} x {item['quantity']} "
                    f"= PHP {item['price'] * item['quantity']:.2f}"
                )

            print(f"Total: PHP {order['total']:.2f}")
        else:
            print("Invalid order number!")

    pause()


# ==========================================
# 11. MAIN MENU
# ==========================================

def main_menu():

    while True:

        print("\n")
        print("=" * 45)
        print("          ROI'S KARINDERYA")
        print("             ORDERING SYSTEM")
        print("=" * 45)

        print("[1] Customer Information")
        print("[2] View Food Menu")
        print("[3] Place an Order")
        print("[4] Manage Shopping Cart")
        print("[5] Remove an Order")
        print("[6] Calculate Total Bill")
        print("[7] Apply Discount")
        print("[8] Payment Section")
        print("[9] Generate Receipt")
        print("[10] Order History")
        print("[0] Exit Program")

        print("=" * 45)

        choice = input("Enter your choice: ")

        if choice == "1":
            customer_information()

        elif choice == "2":
            view_menu()

        elif choice == "3":
            place_order()

        elif choice == "4":
            manage_cart()

        elif choice == "5":
            remove_order()

        elif choice == "6":
            calculate_bill()

        elif choice == "7":
            apply_discount()

        elif choice == "8":
            payment_section()

        elif choice == "9":
            generate_receipt()

        elif choice == "10":
            view_order_history()

        elif choice == "0":
            print("\nThank you for using Roi's Karinderya App!")
            print("Have a great day!")
            break

        else:
            print("\nInvalid choice! Please select from 0 to 10.")


# ==========================================
# RUN PROGRAM
# ==========================================

main_menu()
