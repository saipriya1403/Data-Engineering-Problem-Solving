sentence = "Python SQL and PySpark are useful for data engineering"

words = sentence.split()

longest_word = max(words, key=len)

print("Longest word:", longest_word)
print("Length:", len(longest_word))
