numbers = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

current = best = numbers[0]

for num in numbers[1:]:
    current = max(num, current + num)
    best = max(best, current)

print("Maximum sum:", best)
