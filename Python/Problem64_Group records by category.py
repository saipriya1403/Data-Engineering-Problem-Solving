products = [
    ("Laptop", "Electronics"),
    ("Mobile", "Electronics"),
    ("Shirt", "Clothing"),
    ("Jeans", "Clothing"),
    ("Tablet", "Electronics")
]

grouped_products = {}

for product, category in products:
    if category not in grouped_products:
        grouped_products[category] = []

    grouped_products[category].append(product)

for category, items in grouped_products.items():
    print(category, ":", items)
