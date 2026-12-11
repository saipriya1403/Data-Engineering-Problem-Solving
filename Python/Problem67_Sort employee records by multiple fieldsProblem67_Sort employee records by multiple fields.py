employees = [
    {"name": "Ravi", "salary": 50000},
    {"name": "Anu", "salary": 60000},
    {"name": "Kiran", "salary": 50000},
    {"name": "Priya", "salary": 70000}
]

sorted_employees = sorted(
    employees,
    key=lambda x: (-x["salary"], x["name"])
)

for emp in sorted_employees:
    print(emp)
