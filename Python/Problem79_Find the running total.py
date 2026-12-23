sales = [100, 200, 150, 300]

total = 0
running_total = []

for amount in sales:
    total += amount
    running_total.append(total)

print("Running total:", running_total)
