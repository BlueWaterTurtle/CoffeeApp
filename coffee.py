import csv

INVENTORY_FILE = 'inventory.csv'

def load_inventory(filename):
    inventory = []
    with open(filename, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            row['price'] = float(row['price'])
            row['stock'] = int(row['stock'])
            inventory.append(row)
    return inventory

def save_inventory(filename, inventory):
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['name', 'price', 'stock', 'url']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for item in inventory:
            writer.writerow(item)

def display_menu(inventory):
    print("\n--- Coffee Menu ---")
    for idx, item in enumerate(inventory, 1):
        print(f"{idx}. {item['name']} - ${item['price']:.2f} ({item['stock']} available)")
        print(f"    URL: {item['url']}")
    print("-------------------")

def get_choice(prompt, min_value, max_value):
    while True:
        try:
            choice = int(input(prompt))
            if min_value <= choice <= max_value:
                return choice
        except ValueError:
            pass
        print(f"Enter a number between {min_value} and {max_value}.")

def add_to_cart(inventory, cart):
    display_menu(inventory)
    choice = get_choice("Select item to add to cart (number): ", 1, len(inventory))
    item = inventory[choice - 1]
    if item['stock'] == 0:
        print(f"Sorry, {item['name']} is out of stock.")
        return
    qty = get_choice(f"How many {item['name']} to add (max {item['stock']}): ", 1, item['stock'])
    item['stock'] -= qty
    if item['name'] in cart:
        cart[item['name']]['quantity'] += qty
    else:
        cart[item['name']] = {
            'price': item['price'],
            'url': item['url'],
            'quantity': qty
        }
    print(f"Added {qty} {item['name']}(s) to your cart.")

def show_cart(cart):
    print("\n--- Your Cart ---")
    if not cart:
        print("Cart is empty.")
        return
    total = 0
    for name, info in cart.items():
        subtotal = info['price'] * info['quantity']
        total += subtotal
        print(f"{name} x {info['quantity']} @ ${info['price']:.2f} ea = ${subtotal:.2f}")
        print(f"URL: {info['url']}")
    print(f"Total: ${total:.2f}")
    print("-----------------")

def checkout(cart):
    show_cart(cart)
    if not cart:
        print("Nothing to checkout.")
        return
    confirm = input("Proceed to checkout? (y/n): ").lower()
    if confirm == 'y':
        print("Thank you for your purchase!")
        cart.clear()
    else:
        print("Checkout cancelled.")

def main():
    inventory = load_inventory(INVENTORY_FILE)
    cart = {}
    while True:
        print("\n1. View Coffee Menu")
        print("2. Add to Cart")
        print("3. View Cart")
        print("4. Checkout")
        print("5. Exit")
        choice = get_choice("Choose an option: ", 1, 5)
        if choice == 1:
            display_menu(inventory)
        elif choice == 2:
            add_to_cart(inventory, cart)
            save_inventory(INVENTORY_FILE, inventory)
        elif choice == 3:
            show_cart(cart)
        elif choice == 4:
            checkout(cart)
            save_inventory(INVENTORY_FILE, inventory)
        elif choice == 5:
            print("Goodbye!")
            break

if __name__ == '__main__':
    main()
    input("Press Enter to exit...")
