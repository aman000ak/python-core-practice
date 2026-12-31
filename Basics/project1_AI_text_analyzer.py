# AI Text Data Analyzer
# Mini project
# Today, you will build your first basic text-processing application.

# Project name: AI Text Analyzer (Python Foundation)

# Your application should:
# 1. Take a paragraph from the user.
# 2. Convert all text into lowercase.
# 3. Count total characters.
# 4. Count total words.
# 5. Count unique words.
# 6. Find the most frequently used word.
# 7. Display all unique words.
# 8. Store the results in a dictionary.

import string

# 1. Take a paragraph from the user
paragraph = input("Enter the paragraph: ")

# 2. Convert all text into lowercase
lower_text = paragraph.lower()

# 3. Count total characters (including spaces)
char_count = len(lower_text)

# Clean punctuation and split into a list of words
words = [word.strip(string.punctuation) for word in lower_text.split()]
words = [word for word in words if word]  # Remove any empty strings

# 4. Count total words
word_count = len(words)

# 5. Count unique words & 7. Display all unique words
unique_words = set(words)
unique_word_count = len(unique_words)

# Count frequency of each word
word_frequency = {}
for word in words:
    word_frequency[word] = word_frequency.get(word, 0) + 1

# 6. Find the most frequently used word
most_frequent_word = (
    max(word_frequency, key=word_frequency.get) if word_frequency else None
)

# 8. Store the results in a dictionary
analysis_result = {
    "lowercase_text": lower_text,
    "total_characters": char_count,
    "total_words": word_count,
    "unique_words_count": unique_word_count,
    "unique_words": list(unique_words),
    "most_frequent_word": most_frequent_word,
    "word_frequencies": word_frequency,
}

# Display the final dictionary cleanly
print("\n--- AI Text Analysis Result ---")
for key, value in analysis_result.items():
    print(f"{key}: {value}")
