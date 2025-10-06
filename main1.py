#importing
from products_list import products

# take empty one
cart = []

# -------- helper functions --------
def find_product(products, product_id):
    for p in products:
        if p["id"] == product_id:
            return p
    return None

def find_cart_item(cart, product_id):
    for c in cart:
        if c["id"] == product_id:
            return c
    return None

def calculate_total(cart):
    total = 0
    for i in cart:
        total += i["price"] * i["quantity"]
    return total

# -------- view functions --------
def view_products(products):
    """Show all available products"""
    print("\n=== Available Products ===")
    for p in products:
        print(f"ID: {p['id']} | {p['name']} - ₹{p['price']}")

def view_cart(cart):
    """Print cart contents and total."""
    if not cart:
        print("\nYour cart is empty.")
        return

    print("\n=== Your Cart ===")
    for item in cart:
        subtotal = item["price"] * item["quantity"]
        print(f"{item['name']:<12} x{item['quantity']:>2}  @ ₹{item['price']:>6}  = ₹{subtotal}")
    total = calculate_total(cart)
    print("-------------------------------")
    print(f"Total amount: ₹{total}")
    print("===============================")

# -------- core actions --------
def add_to_cart(products, cart, product_id, qty):
    if qty <= 0:
        print("Quantity must be more than one")
        return
    product = find_product(products, product_id)
    if not product:
        print("Invalid product ID")
        return
    existing = find_cart_item(cart, product_id)
    if existing:
        existing["quantity"] += qty
        print(f"Increasing {existing['name']} to quantity {existing['quantity']}")
        return
    if len(cart) >= 8:
        print("Cart list limit reached")
        return
    cart.append({
        "id": product["id"],
        "name": product["name"],
        "price": product["price"],
        "quantity": qty
    })
    print(f"Added {qty} * {product['name']} to cart")

def update_cart(cart, product_id, new_qty):
    item = find_cart_item(cart, product_id)
    if not item:
        print("Product not found")
        return
    if new_qty < 0:
        print("Quantity must be zero or positive")
        return
    if new_qty == 0:
        cart.remove(item)
        print(f"Removed {item['name']} from cart")
        return
    item["quantity"] = new_qty
    print(f"Updated {item['name']} to quantity {item['quantity']}")

def remove_from_cart(cart, product_id):
    item = find_cart_item(cart, product_id)
    if not item:
        print("Product not found in cart")
        return
    cart.remove(item)
    print(f"Removed {item['name']} from cart")

def checkout(cart):
    if not cart:
        print("Cart is empty, nothing to checkout")
        return
    print("\n==== Checkout ====")
    for item in cart:
        subtotal = item["price"] * item["quantity"]
        print(f"{item['name']:<12} x{item['quantity']:>2} = ₹{subtotal}")
    total = calculate_total(cart)
    print(f"Final amount: ₹{total}")
    print("Thank you for shopping with us!")
    cart.clear()

# -------- menu loop --------
def menu():
    """Main menu loop"""
    while True:
        print("\n=== Shopping Cart ===")
        print("1. View Products")
        print("2. Add to Cart")
        print("3. View Cart")
        print("4. Update Cart")
        print("5. Remove from Cart")
        print("6. Checkout")
        print("7. Exit")
        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            view_products(products)
        elif choice == "2":
            try:
                product_id = int(input("Product ID: "))
                qty = int(input("Quantity: "))
                add_to_cart(products, cart, product_id, qty)
            except ValueError:
                print("Please enter integer values only")
        elif choice == "3":
            view_cart(cart)
        elif choice == "4":
            try:
                product_id = int(input("Product ID to update: "))
                qty = int(input("New quantity: "))
                update_cart(cart, product_id, qty)
            except ValueError:
                print("Please enter integer values only")
        elif choice == "5":
            try:
                product_id = int(input("Product ID to remove: "))
                remove_from_cart(cart, product_id)
            except ValueError:
                print("Invalid input")
        elif choice == "6":
            checkout(cart)
        elif choice == "7":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice, please enter a number between 1 and 7")

if __name__ == "__main__":
    menu()
