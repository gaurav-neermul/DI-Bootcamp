# "" 
# Exercise 3: Working on a paragraph
# Find an interesting paragraph of text online. (Please keep it appropriate to the social context of our class.)
# Paste it to your code, and store it in a variable.
# Let’s analyze the paragraph. Print out a nicely formatted message saying:
# How many characters it contains (this one is easy…).
# How many sentences it contains.
# How many words it contains.
# How many unique words it contains.
# Bonus: How many non-whitespace characters it contains.
# Bonus: The average amount of words per sentence in the paragraph.
# Bonus: the amount of non-unique words in the paragraph.


paragraph = """
Technology has changed the way people learn and communicate.
Students can now access information from almost anywhere in the world.
Online learning allows people to develop new skills at their own pace.
However, technology should be used responsibly because understanding
and critical thinking remain important parts of education.
"""

# 1. Count characters
characters = len(paragraph)

# 2. Count sentences
sentences = paragraph.count(".") + paragraph.count("!") + paragraph.count("?")

# 3. Count words
words = paragraph.split()
total_words = len(words)

# 4. Count unique words
unique_words = set(word.lower().strip(".,!?;:\"'()") for word in words)
total_unique_words = len(unique_words)

# 5. Count non-whitespace characters
non_whitespace = len(paragraph.replace(" ", "").replace("\n", "").replace("\t", ""))

# 6. Calculate average words per sentence
average = total_words / sentences

# 7. Count non-unique words
non_unique_words = total_words - total_unique_words

# Display results
print("===== PARAGRAPH ANALYSIS =====")
print("Characters:", characters)
print("Sentences:", sentences)
print("Words:", total_words)
print("Unique words:", total_unique_words)
print("Non-whitespace characters:", non_whitespace)
print("Average words per sentence:", round(average, 2))
print("Non-unique words:", non_unique_words)
