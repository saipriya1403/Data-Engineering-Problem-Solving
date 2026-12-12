employees = [
    {"emp_id": 101, "name": "Anu", "salary": 50000},
    {"emp_id": 102, "name": "Ravi", "salary": 45000},
    {"emp_id": 101, "name": "Anu", "salary": 50000},
    {"emp_id": 103, "name": "Priya", "salary": 60000}
]

unique_employees = []
seen_ids = set()

for emp in employees:
    if emp["emp_id"] not in seen_ids:
        unique_employees.append(emp)
        seen_ids.add(emp["emp_id"])

print(unique_employees)
