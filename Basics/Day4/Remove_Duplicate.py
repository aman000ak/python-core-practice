def remove_duplicate(text):
    words = text.split()
    unique_word = list(dict.fromkeys(words))
    return " ".join(unique_word)


sentence = "hello world hello python world"
print(remove_duplicate(sentence))
