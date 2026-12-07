emp_ids = [101, 102, 103, 101, 104, 102, 105]

seen = set()
duplicates = set()

for emp_id in emp_ids:
    if emp_id in seen:
        duplicates.add(emp_id)
    else:
        seen.add(emp_id)

print(sorted(duplicates))
