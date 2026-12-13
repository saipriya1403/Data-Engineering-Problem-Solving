source_employees = [
    {"emp_id": 101, "name": "Anu"},
    {"emp_id": 102, "name": "Ravi"},
    {"emp_id": 103, "name": "Priya"},
    {"emp_id": 104, "name": "Kiran"}
]

target_ids = {101, 102}

new_employees = []

for emp in source_employees:
    if emp["emp_id"] not in target_ids:
        new_employees.append(emp)

print("New employees:")
for emp in new_employees:
    print(emp)
