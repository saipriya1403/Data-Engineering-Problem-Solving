word = "Madam"

cleaned_word = word.lower()

if cleaned_word == cleaned_word[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")
