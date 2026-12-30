# Create a dictionary that counts how many times each word occurs in a document.
document = "Python is easy to learn and Python is powerful for data and AI"

words = document.lower().split()

word_count = {}

for word in words:
    word_count[word] = word_count.get(word, 0) + 1
print(word_count)

# Using collections.Counter (Shortest Built-in Way)
from collections import Counter

word_count = dict(Counter(document.lower().split()))

print(word_count)
