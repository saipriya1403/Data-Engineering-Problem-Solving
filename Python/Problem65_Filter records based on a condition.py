employees = [
    {"name": "Priya", "salary": 60000},
    {"name": "Arun", "salary": 45000},
    {"name": "Kiran", "salary": 75000},
    {"name": "Meena", "salary": 50000},
    {"name": "Ravi", "salary": 80000}
]

high_salary_employees = []

for employee in employees:
    if employee["salary"] > 50000:
        high_salary_employees.append(employee)

for employee in high_salary_employees:
    print(employee)
