products = [
    {"id": 1, "name": "Laptop", "price": 45000},
    {"id": 2, "name": "Smartphone", "price": 15000},
    {"id": 3, "name": "Headphones", "price": 2000},
    {"id": 4, "name": "Keyboard", "price": 1200},
    {"id": 5, "name": "Mouse", "price": 800},
    {"id": 6, "name": "Charger", "price": 500},
    {"id": 7, "name": "USB Cable", "price": 300},
    {"id": 8, "name": "Backpack", "price": 2500}
]
cart = []
def view_products():
    print("\nID  Name           Price")
    for p in products:
        print(f"{p['id']:<3} {p['name']:<13} {p['price']}")
def add_to_cart():
    if len(cart) >= 8: print("Cart full!"); return
    pid = int(input("Product ID: "))
    qty = int(input("Quantity: "))
    p = next((x for x in products if x['id']==pid), None)
    if not p: print("Invalid ID"); return
    c = next((x for x in cart if x['id']==pid), None)
    if c: c['quantity'] += qty
    else: cart.append({"id": p['id'], "name": p['name'], "price": p['price'], "quantity": qty})
def view_cart():
    if not cart: print("\nCart is empty.\n"); return
    total = 0
    print("\nID  Name           Price  Qty  Subtotal")
    for c in cart:
        subtotal = c['price']*c['quantity']
        total+=subtotal
        print(f"{c['id']:<3} {c['name']:<13} {c['price']:<6} {c['quantity']:<4} {subtotal}")
    print(f"Total: {total}\n")
def update_cart():
    pid = int(input("Product ID to update: "))
    qty = int(input("New Quantity: "))
    c = next((x for x in cart if x['id']==pid), None)
    if c: c['quantity']=qty
    else: print("Item not in cart")
def remove_from_cart():
    pid = int(input("Product ID to remove: "))
    c = next((x for x in cart if x['id']==pid), None)
    if c: cart.remove(c)
    else: print("Item not in cart")
def checkout():
    if not cart: print("Cart empty"); return
    view_cart()
    cart.clear()
    print("Thank you!")
def menu():
    while True:
        print("1.View Products 2.Add 3.View Cart 4.Update 5.Remove 6.Checkout 7.Exit")
        choice = input("Choice: ")
        if choice=='1': view_products()
        elif choice=='2': add_to_cart()
        elif choice=='3': view_cart()
        elif choice=='4': update_cart()
        elif choice=='5': remove_from_cart()
        elif choice=='6': checkout()
        elif choice=='7': break
        else: print("Invalid choice")
if __name__=="__main__":
    menu()

