# shopping_cart_oop.py

class Product:
    def _init_(self, pid, name, price):
        self.id = pid
        self.name = name
        self.price = price


class CartItem:
    def _init_(self, product, quantity):
        self.product = product
        self.quantity = quantity

    def subtotal(self):
        return self.product.price * self.quantity


class ShoppingCart:
    def _init_(self):
        self.cart = []

    def add_to_cart(self, product, quantity):
        if len(self.cart) >= 8:
            print("⚠ Cart limit reached (max 8 items).")
            return
        for item in self.cart:
            if item.product.id == product.id:
                item.quantity += quantity
                print(f"✅ Updated {item.product.name} quantity to {item.quantity}.")
                return
        self.cart.append(CartItem(product, quantity))
        print(f"✅ Added {quantity} x {product.name} to cart.")

    def view_cart(self):
        if not self.cart:
            print("\n🛒 Your cart is empty.")
            return
        print("\n=== Your Cart ===")
        total = 0
        for item in self.cart:
            print(f"{item.product.name} (x{item.quantity}) - ₹{item.subtotal()}")
            total += item.subtotal()
        print(f"-------------------------\nTotal: ₹{total}\n=========================")

    def update_cart(self, pid, quantity):
        for item in self.cart:
            if item.product.id == pid:
                item.quantity = quantity
                print(f"🔄 Updated {item.product.name} to quantity {quantity}.")
                return
        print("❌ Product not found in cart.")

    def remove_from_cart(self, pid):
        for item in self.cart:
            if item.product.id == pid:
                self.cart.remove(item)
                print(f"🗑 Removed {item.product.name} from cart.")
                return
        print("❌ Product not found in cart.")

    def checkout(self):
        if not self.cart:
            print("\n🛒 Cart is empty. Nothing to checkout.")
            return
        print("\n=== Checkout Bill ===")
        total = 0
        for item in self.cart:
            print(f"{item.product.name} (x{item.quantity}) - ₹{item.subtotal()}")
            total += item.subtotal()
        print(f"-------------------------\nFinal Amount: ₹{total}")
        print("🎉 Thank you for shopping with us!\n")
        self.cart.clear()


class Shop:
    def _init_(self):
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
        self.cart = ShoppingCart()

    def view_products(self):
        print("\n=== Available Products ===")
        for p in self.products:
            print(f"ID: {p.id} | {p.name} - ₹{p.price}")
        print("==========================")

    def get_product_by_id(self, pid):
        for p in self.products:
            if p.id == pid:
                return p
        return None

    def menu(self):
        while True:
            print("\n===== Shopping Cart =====")
            print("1. View Products")
            print("2. Add to Cart")
            print("3. View Cart")
            print("4. Update Cart")
            print("5. Remove from Cart")
            print("6. Checkout")
            print("7. Exit")
            choice = input("Enter your choice: ")

            if choice == "1":
                self.view_products()
            elif choice == "2":
                try:
                    pid = int(input("Enter Product ID: "))
                    qty = int(input("Enter Quantity: "))
                    product = self.get_product_by_id(pid)
                    if product:
                        self.cart.add_to_cart(product, qty)
                    else:
                        print("❌ Invalid Product ID.")
                except ValueError:
                    print("⚠ Please enter valid numbers.")
            elif choice == "3":
                self.cart.view_cart()
            elif choice == "4":
                try:
                    pid = int(input("Enter Product ID to update: "))
                    qty = int(input("Enter New Quantity: "))
                    self.cart.update_cart(pid, qty)
                except ValueError:
                    print("⚠ Please enter valid numbers.")
            elif choice == "5":
                try:
                    pid = int(input("Enter Product ID to remove: "))
                    self.cart.remove_from_cart(pid)
                except ValueError:
                    print("⚠ Please enter valid numbers.")
            elif choice == "6":
                self.cart.checkout()
            elif choice == "7":
                print("👋 Exiting... Goodbye!")
                break
            else:
                print("❌ Invalid choice. Try again.")


if __name__== "__main__":
    shop = Shop()
    shop.menu()