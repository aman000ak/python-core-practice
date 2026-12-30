# Reverse a string without using a built-in reverse method.

# Method 1: Using a for Loop (Recommended for Interviews)
text = "Python"
rev_tex = " "
for char in text:
    rev_tex = char + rev_tex
print(rev_tex)

# Method 2: Using String Slicing (Shortest Pythonic Way)
text = "Python"
reversed_text = text[::-1]

print(reversed_text)

# Method 3: Using a while Loop with Indexing
text = "Python"
reversed_text = ""
index = len(text) - 1

while index >= 0:
    reversed_text += text[index]
    index -= 1

print(reversed_text)
