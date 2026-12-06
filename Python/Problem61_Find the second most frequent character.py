text = "successengineering"

frequency = {}

for char in text:
    frequency[char] = frequency.get(char, 0) + 1

sorted_chars = sorted(
    frequency.items(),
    key=lambda item: item[1],
    reverse=True
)

print("Character:", sorted_chars[1][0])
print("Frequency:", sorted_chars[1][1])
