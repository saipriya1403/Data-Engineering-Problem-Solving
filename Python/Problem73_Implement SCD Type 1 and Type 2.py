customers = [
    {"customer_id": 1, "name": "Anu", "city": "Chennai"},
    {"customer_id": 2, "name": "Ravi", "city": "Hyderabad"}
]

updates = [
    {"customer_id": 1, "name": "Anu", "city": "Bangalore"}
]

for update in updates:
    for customer in customers:
        if customer["customer_id"] == update["customer_id"]:
            customer["name"] = update["name"]
            customer["city"] = update["city"]

print(customers)

customers = [
    {
        "customer_id": 1,
        "name": "Anu",
        "city": "Chennai",
        "effective_from": "2026-01-01",
        "effective_to": "9999-12-31",
        "is_current": True
    }
]

updates = [
    {"customer_id": 1, "name": "Anu", "city": "Bangalore"}
]

change_date = "2026-12-17"

for update in updates:
    for customer in customers:
        if customer["customer_id"] == update["customer_id"] and customer["is_current"]:
            if customer["city"] != update["city"]:
                customer["effective_to"] = change_date
                customer["is_current"] = False

                customers.append({
                    "customer_id": update["customer_id"],
                    "name": update["name"],
                    "city": update["city"],
                    "effective_from": change_date,
                    "effective_to": "9999-12-31",
                    "is_current": True
                })
                break

for customer in customers:
    print(customer)
