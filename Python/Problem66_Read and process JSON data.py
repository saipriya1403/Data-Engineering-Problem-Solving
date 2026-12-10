import json

json_data = '''
[
    {"emp_id": 101, "name": "Priya", "salary": 60000},
    {"emp_id": 102, "name": "Arun", "salary": 45000},
    {"emp_id": 103, "name": "Kiran", "salary": 75000},
    {"emp_id": 104, "name": "Meena", "salary": 40000}
]
'''

employees = json.loads(json_data)

for employee in employees:
    if employee["salary"] > 50000:
        print(employee["name"])
