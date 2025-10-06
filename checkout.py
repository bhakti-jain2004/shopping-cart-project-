# checkout.py

from cart import cart

def checkout():
    if not cart:
        print("\nYour cart is empty! Add some items first.")
        return

    total = sum(item["price"] for item in cart)
    print("\n=== Checkout ===")
    print(f"Total amount to pay: ₹{total}")
    confirm = input("Proceed to payment? (yes/no): ").lower()

    if confirm == "yes":
        cart.clear()
        print("✅ Payment successful! Thank you for shopping.")
    else:
        print("❌ Checkout cancelled.")
