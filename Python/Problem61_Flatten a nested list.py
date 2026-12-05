numbers = [
    [10, 20],
    [30, 40],
    [50, 60]
]

flat_list = []

for sublist in numbers:
    for num in sublist:
        flat_list.append(num)

print(flat_list)
