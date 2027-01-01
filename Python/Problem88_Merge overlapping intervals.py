slots = [[8, 10], [1, 3], [2, 6], [9, 12]]
merged = []

for start, end in sorted(slots):
    if merged and start <= merged[-1][1]:
        merged[-1][1] = max(merged[-1][1], end)
    else:
        merged.append([start, end])

print(merged)
