from functools import reduce


# Function 1: Clean text
def clean_text(text):
    return text.strip().lower()


# Function 2: Count words
def count_words(text):
    return len(text.split())


# Function 3: Find long words
def find_long_words(words):
    return list(filter(lambda word: len(word) > 5, words))


# Function 4: Convert words to uppercase
def uppercase_words(words):
    return list(map(str.upper, words))


# Function 5: Count total characters in words
def total_characters(words):
    return reduce(lambda total, word: total + len(word), words, 0)


# Main program
document = "  Artificial Intelligence is changing the world of technology  "

cleaned = clean_text(document)

words = cleaned.split()

long_words = find_long_words(words)

upper_words = uppercase_words(words)

characters = total_characters(words)


print("Original:", document)
print("Cleaned:", cleaned)
print("Word count:", count_words(cleaned))
print("Long words:", long_words)
print("Uppercase words:", upper_words)
print("Total characters:", characters)
