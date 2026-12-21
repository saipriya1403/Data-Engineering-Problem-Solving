employees = ["Anu", "Ravi", "Arun", "Priya", "Amit", "Kiran"]

count = 0

for name in employees:
    if name.startswith("A"):
        count += 1

print("Employees starting with A:", count)
