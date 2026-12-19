employees = [
    {"id": 1, "name": "Anu", "salary": 50000,
     "email": "anu@gmail.com"},

    {"id": 2, "name": "Ravi", "salary": -1000,
     "email": "ravi@gmail.com"},

    {"id": None, "name": "Priya", "salary": 45000,
     "email": "priya@gmail.com"},

    {"id": 4, "name": "", "salary": 30000,
     "email": "invalid_email"},

    {"id": 5, "name": "Kiran", "salary": 60000,
     "email": "kiran@gmail.com"}
]valid_records = []
invalid_records = []

for emp in employees:

    errors = []

    if emp["id"] is None:
        errors.append("Missing employee ID")

    if not emp["name"].strip():
        errors.append("Missing employee name")

    if emp["salary"] is None or emp["salary"] <= 0:
        errors.append("Invalid salary")

    if "@" not in emp["email"]:
        errors.append("Invalid email")

    if len(errors) == 0:
        valid_records.append(emp)
    else:
        invalid_records.append({
            "employee": emp,
            "errors": errors
        })

print("VALID RECORDS:")
for record in valid_records:
    print(record)

print("\nINVALID RECORDS:")
for record in invalid_records:
    print(record)

print("\nValid count:", len(valid_records))
print("Invalid count:", len(invalid_records))
