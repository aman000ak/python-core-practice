# Given a list of words, identify unique words using sets.
words = ["python", "code", "learning", "python", "github", "code"]

unique_words = set(words)

print(unique_words)

# Handling Case Sensitivity (e.g., "Python" vs "python")
words = ["Python", "code", "Learning", "python", "GitHub", "CODE"]

unique_words = {word.lower() for word in words}

print(unique_words)
