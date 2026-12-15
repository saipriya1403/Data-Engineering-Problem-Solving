transactions = [
    {"order_id": 101, "product": "Laptop", "quantity": 2, "price": 50000},
    {"order_id": 102, "product": "Mouse", "quantity": 3, "price": 500},
    {"order_id": 103, "product": "Keyboard", "quantity": 0, "price": 1000},
    {"order_id": 104, "product": "Monitor", "quantity": 2, "price": 12000},
    {"order_id": 105, "product": "Tablet", "quantity": 1, "price": -500}
]

# Extract and validate
valid_transactions = []

for record in transactions:
    if record["quantity"] > 0 and record["price"] > 0:

        # Transform
        record["total_amount"] = (
            record["quantity"] * record["price"]
        )

        valid_transactions.append(record)

# Display final data
print("Clean Transactions:")

for record in valid_transactions:
    print(record)

print("Total Sales:", sum(
    record["total_amount"]
    for record in valid_transactions
))
