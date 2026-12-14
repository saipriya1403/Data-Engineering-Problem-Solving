source_employees = [
    {"emp_id": 101, "name": "Anu", "salary": 55000},
    {"emp_id": 102, "name": "Ravi", "salary": 45000},
    {"emp_id": 103, "name": "Priya", "salary": 65000}
]

target_employees = [
    {"emp_id": 101, "name": "Anu", "salary": 50000},
    {"emp_id": 102, "name": "Ravi", "salary": 45000},
    {"emp_id": 104, "name": "Kiran", "salary": 60000}
]

# Create target lookup dictionary
target_lookup = {
    emp["emp_id"]: emp
    for emp in target_employees
}

updated_employees = []
new_employees = []

for emp in source_employees:

    emp_id = emp["emp_id"]

    if emp_id not in target_lookup:
        new_employees.append(emp)

    elif emp["salary"] != target_lookup[emp_id]["salary"]:
        updated_employees.append(emp)

print("Updated employees:", updated_employees)
print("New employees:", new_employees)
