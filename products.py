# products.py

products = [
    {"id": 1, "name": "Laptop", "price": 60000},
    {"id": 2, "name": "Headphones", "price": 1500},
    {"id": 3, "name": "Keyboard", "price": 800},
    {"id": 4, "name": "Mouse", "price": 500},
]

def show_products():
    print("\nAvailable Products:")
    for p in products:
        print(f"{p['id']}. {p['name']} - ₹{p['price']}")
