
# Food Order Management System

menu = {
    1: {"name": "Burger", "price": 120},
    2: {"name": "Pizza", "price": 200},
    3: {"name": "Sandwich", "price": 100},
    4: {"name": "Biryani", "price": 180},
    5: {"name": "Coke", "price": 50}
}

cart = []


def show_menu():
    print("\n===== FOOD MENU =====")
    for number, item in menu.items():
        print(f"{number}. {item['name']} - ₹{item['price']}")


def add_item():
    show_menu()

    choice = int(input("\nEnter food number: "))

    if choice in menu:
        quantity = int(input("Enter quantity: "))

        item = {
            "name": menu[choice]["name"],
            "price": menu[choice]["price"],
            "quantity": quantity
        }

        cart.append(item)
        print("Item added successfully!")
    else:
        print("Invalid food number.")


def view_order():
    if not cart:
        print("\nYour cart is empty.")
        return

    print("\n===== YOUR ORDER =====")
    total = 0

    for item in cart:
        amount = item["price"] * item["quantity"]
        total += amount
        print(f"{item['name']} x {item['quantity']} = ₹{amount}")

    print("----------------------")
    print(f"Total Bill = ₹{total}")


def main():
    while True:
        print("\n===== FOOD ORDER SYSTEM =====")
        print("1. Show Menu")
        print("2. Add Item")
        print("3. View Order")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_menu()
        elif choice == "2":
            add_item()
        elif choice == "3":
            view_order()
        elif choice == "4":
            print("Thank you for ordering!")
            break
        else:
            print("Invalid choice.")


main()