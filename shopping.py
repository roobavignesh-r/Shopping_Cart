# Shopping Cart Mini Project

cart = {}

def add_item():
    name = input("Enter item name: ").lower()
    price = float(input("Enter item price: "))
    quantity = int(input("Enter quantity: "))

    if name in cart:
        cart[name]["quantity"] += quantity
    else:
        cart[name] = {"price": price, "quantity": quantity}

    print(f"{name} added to cart.\n")


def remove_item():
    name = input("Enter item name to remove: ").lower()
    if name in cart:
        del cart[name]
        print(f"{name} removed from cart.\n")
    else:
        print("Item not found in cart.\n")


def view_cart():
    if not cart:
        print("Your cart is empty.\n")
        return

    print("\nYour Cart:")
    print("-" * 30)
    total = 0

    for item, details in cart.items():
        item_total = details["price"] * details["quantity"]
        total += item_total
        print(f"{item.title()} - ₹{details['price']} x {details['quantity']} = ₹{item_total}")

    print("-" * 30)
    print(f"Total: ₹{total}\n")


def main():
    while True:
        print("==== Shopping Cart Menu ====")
        print("1. Add Item")
        print("2. Remove Item")
        print("3. View Cart")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            add_item()
        elif choice == "2":
            remove_item()
        elif choice == "3":
            view_cart()
        elif choice == "4":
            print("Thank you for shopping!")
            break
        else:
            print("Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()