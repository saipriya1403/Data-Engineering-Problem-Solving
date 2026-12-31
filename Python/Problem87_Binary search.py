numbers = [10, 20, 30, 40, 50, 60]
target = 50

low, high = 0, len(numbers) - 1
position = -1

while low <= high:
    mid = (low + high) // 2
    if numbers[mid] == target:
        position = mid
        break
    elif numbers[mid] < target:
        low = mid + 1
    else:
        high = mid - 1

print("Position:", position)
