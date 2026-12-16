sales = [
    {"product": "Laptop", "quantity": 2, "price": 50000},
    {"product": "Mouse", "quantity": 3, "price": 500},
    {"product": "Laptop", "quantity": 1, "price": 50000},
    {"product": "Monitor", "quantity": 2, "price": 12000},
    {"product": "Mouse", "quantity": 2, "price": 500}
]

product_revenue = {}

for record in sales:
    product = record["product"]

    revenue = record["quantity"] * record["price"]

    if product not in product_revenue:
        product_revenue[product] = 0

    product_revenue[product] += revenue

print("Product-wise Revenue:")

for product, revenue in product_revenue.items():
    print(product, revenue)
