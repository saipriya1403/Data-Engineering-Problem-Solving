sentence = "python sql python pyspark sql python"

words = sentence.split()

frequency = {}

for word in words:
    frequency[word] = frequency.get(word, 0) + 1

most_frequent = max(frequency, key=frequency.get)

print("Word frequency:", frequency)
print("Most frequent word:", most_frequent)
print("Count:", frequency[most_frequent])
