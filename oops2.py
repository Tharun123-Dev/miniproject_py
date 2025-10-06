# 🛍 Shopping Cart using OOP (Simple & Explained)

# 1️⃣ Product class - to store each product details
class Product:
    def __init__(self, pid, name, price):  # ✅ double underscores
        self.id = pid
        self.name = name
        self.price = price


# 2️⃣ CartItem class - combines product with quantity
class CartItem:
    def __init__(self, product, quantity):  # ✅ double underscores
        self.product = product
        self.quantity = quantity

    # subtotal = price * quantity
    def subtotal(self):
        return self.product.price * self.quantity


# 3️⃣ ShoppingCart class - main logic
class ShoppingCart:
    def __init__(self):  # ✅ double underscores
        # Predefined product list
        self.products = [
            Product(1, "Laptop", 45000),
            Product(2, "Smartphone", 15000),
            Product(3, "Headphones", 2000),
            Product(4, "Keyboard", 1200),
            Product(5, "Mouse", 800),
            Product(6, "Charger", 500),
            Product(7, "USB Cable", 300),
            Product(8, "Backpack", 2500)
        ]
        # Empty cart to store selected items
        self.cart = []

    # Show all available products
    def view_products(self):
        print("\n📦 Available Products:")
        for p in self.products:
            print(f"{p.id}. {p.name} - ₹{p.price}")

    # Add product to cart
    def add_to_cart(self, pid, quantity):
        product = next((p for p in self.products if p.id == pid), None)
        if not product:
            print("❌ Invalid Product ID.")
            return

        # If already in cart, increase quantity
        for item in self.cart:
            if item.product.id == pid:
                item.quantity += quantity
                print(f"✅ Updated {product.name} quantity to {item.quantity}")
                return

        # Cart limit check
        if len(self.cart) >= 8:
            print("❌ Cart limit reached (max 8 items).")
            return

        # Add new item
        self.cart.append(CartItem(product, quantity))
        print(f"✅ Added {product.name} x{quantity} to cart.")

    # View cart items
    def view_cart(self):
        if not self.cart:
            print("\n🛒 Cart is empty.")
            return

        print("\nYour Cart Items:")
        total = 0
        for item in self.cart:
            sub = item.subtotal()
            print(f"{item.product.name} - ₹{item.product.price} x {item.quantity} = ₹{sub}")
            total += sub

        print(f"\n💰 Total Amount: ₹{total}")

    # Update quantity
    def update_cart(self, pid, quantity):
        for item in self.cart:
            if item.product.id == pid:
                item.quantity = quantity
                print(f"✅ Updated {item.product.name} to {quantity}")
                return
        print("❌ Product not found in cart.")

    # Remove from cart
    def remove_from_cart(self, pid):
        for item in self.cart:
            if item.product.id == pid:
                self.cart.remove(item)
                print(f"🗑 Removed {item.product.name} from cart.")
                return
        print("❌ Product not found in cart.")

    # Checkout
    def checkout(self):
        if not self.cart:
            print("\nCart is empty. Nothing to checkout.")
            return

        self.view_cart()
        print("\n💳 Checkout Successful! Thank you for shopping 🛍")
        self.cart.clear()


# 4️⃣ Menu function
def menu():
    shop = ShoppingCart()

    while True:
        print("\n===== SHOPPING MENU =====")
        print("1. View Products")
        print("2. Add to Cart")
        print("3. View Cart")
        print("4. Update Cart")
        print("5. Remove from Cart")
        print("6. Checkout")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            shop.view_products()
        elif choice == '2':
            pid = int(input("Enter Product ID: "))
            qty = int(input("Enter Quantity: "))
            shop.add_to_cart(pid, qty)
        elif choice == '3':
            shop.view_cart()
        elif choice == '4':
            pid = int(input("Enter Product ID to update: "))
            qty = int(input("Enter new Quantity: "))
            shop.update_cart(pid, qty)
        elif choice == '5':
            pid = int(input("Enter Product ID to remove: "))
            shop.remove_from_cart(pid)
        elif choice == '6':
            shop.checkout()
        elif choice == '7':
            print("👋 Thank you for shopping! Goodbye.")
            break
        else:
            print("❌ Invalid choice. Try again.")


# 5️⃣ Run the program
if __name__ == "__main__":  # ✅ correct main syntax
    menu()
