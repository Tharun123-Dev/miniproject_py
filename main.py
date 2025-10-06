#importing
from products_list import products

#take empty one
cart=[]
# print(products)
#take function for avoid repetition 
def find_product(products,product_id):
    # return next(i for i in products if i["id"]==product_id)  another way
    for p in products:
        if p["id"]==product_id:
            return p
    return None

def find_cart_item(cart, Product_id):
    # return next(item for item in cart if item["id"]==Product_id)
    for c in cart:
        if c["id"]==Product_id:
            return c
    return None

def calculate_total(cart):
    total=0
    # return sum(item["price"]*item["quantity"] for item in cart)
    for i in cart:
        total+=i["price"]*i["quantity"]
        return total
    

#view cart
def view_cart(products):
    if not products:
        print("empty cart")
        return
    print("\n-----Your Cart-----")
    for item in cart:
        print(f"ID: {item["id"]} ,{item["name"]},{item["price"]}")

#add to cart

def add_to_cart(products,cart,product_id,qty):
    if qty<=0:
        print("quantity must be more than one")
        return
    product=find_product(products,product_id)
    if not product:
        print("invalid id")
        return
    existing=find_cart_item(cart,product_id)
    if existing:
        existing["quantity"]+=qty
        print(f"incresing {existing["name"]} to quantity {existing["quantity"]}")
        return
    
    #greater 8
    if len(cart)>=8:
        print("cart list limit reached")
        return
    
    cart.append({
        "id":product["id"],
        "name":product["name"],
        "price":product["price"],
        "quantity":qty
    })
    print(f"added {qty}*{product["name"]}to cart")

#view cart
def view_cart(cart):
    """Print cart contents and total."""
    if not cart:
        print("\n Your cart is empty.")
        return

    print("\n=== Your Cart ===")
    for item in cart:
        subtotal = item["price"] * item["quantity"]
        print(f"{item['name']:<12} x{item['quantity']:>2}  @ ₹{item['price']:>6}  = ₹{subtotal}")
    total = calculate_total(cart)
    print("-------------------------------")
    print(f"Total amount: ₹{total}")
    print("===============================")


#update
def update_cart(cart,product_id,new_qty):
    item=find_cart_item(cart,product_id)
    if not  item:
        print("product not found")
        return
    if new_qty<0:
        print("quantity must be zero or positive")
        return
    if new_qty==0:
        cart.remove(item)
        print(f"removed {item["name"]}from cart")
        return
    item["quantity"]=new_qty
    print(f"updated {item["name"]} to quantity {item["quantity"]}")

#Remove
def remove_from_cart(cart,product_id):
    item=find_cart_item(cart,product_id)
    if not item:
        print("product not found in cart")
        return
    cart.remove(item)  
    print(f"removed {item["name"]} from cart")

#check out and print bill and clear cart

def checkout(cart):
    if not cart:
        print("cart is empty,Nothing to checkout")
        return
    print("\n====checkout====")
    for item in cart:
        subtotal=item["price"]*item["quantity"]
        print(f"{item["name"]:<12} X {item["quantity"]:>2}= ${subtotal}")
    total=calculate_total(cart)
    print(f"Final amout:$ {total}")
    print("Thank you for shopping with Us!")
cart.clear()

#menu of all
def menu():
    """main menu of loop"""
    while True:
        print("\n===shopping cart===")
        print("1.View Products")
        print("2. Add to Cart Products")
        print("3.View Cart")
        print("4.Update Cart")
        print("5.Remove from cart")
        print("6.Checkout")
        print("7.Exit")
        choice=input("enter ypur choice(1-7): ").strip()

        if choice=="1":
            view_cart(products)
        elif choice=="2":
            try:
                product_id=int(input("product id: "))
                qty=int(input("Quantity: "))
                add_to_cart(products,cart,product_id,qty)
            except ValueError:
                print("Please proceed with the integer values only")
        elif choice=="3":
            view_cart(cart)

        elif choice=="4":
            try:
                product_id=int(input("product id to Update: "))
                qty=int(input("New quantity : "))
                update_cart(cart,product_id,qty)
            except ValueError:
                print("Please proceed with the integer values only")

        elif choice=="5":
            try:
                product_id=int(input("product id to remove: "))
        
                remove_from_cart(cart,product_id)
            except ValueError:
                print("Invalid input")
        elif choice=="6":
            checkout(cart)
        elif choice=="7":
            print("exciting Goodbye!")
            break
        else:
            print("invalid choice")
            print("plear enter a number  between 1  and 7")
if __name__=="_main_":
    menu()       
        

        







