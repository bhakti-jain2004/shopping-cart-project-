# cart.py

from products import products

cart = []

def add_to_cart():
    try:
        product_id = int(input("Enter the product ID to add: "))
        for p in products:
            if p["id"] == product_id:
                cart.append(p)
                print(f"✅ {p['name']} added to cart!")
                return
        print("❌ Product not found.")
    except ValueError:
        print("⚠️ Please enter a valid number.")

def view_cart():
    if not cart:
        print("\n🛒 Your cart is empty.")
    else:
        print("\nYour Cart:")
        total = 0
        for i, item in enumerate(cart, start=1):
            print(f"{i}. {item['name']} - ₹{item['price']}")
            total += item["price"]
        print(f"Total = ₹{total}")
