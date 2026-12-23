sales = [100, None, 250, None, 400]

result = []

for value in sales:
    if value is None:
        result.append(0)
    else:
        result.append(value)

print("Cleaned sales:", result)
