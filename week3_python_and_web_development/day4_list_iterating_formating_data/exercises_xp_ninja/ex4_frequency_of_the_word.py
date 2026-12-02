# "" 
# Exercise 4 : Frequency Of The Words
# Instructions
# Write a program that prints the frequency of the words from the input.

# Suppose the following input is supplied to the program:
# New to Python or choosing between Python 2 and Python 3? Read Python 2 or Python 3.

# Then, the output should be:

#     2:2
#     3.:1
#     3?:1
#     New:1
#     Python:5
#     Read:1
#     and:1
#     between:1
#     choosing:1
#     or:2
#     to:1



text = input("Enter a sentence: ")

# Split the sentence into words
words = text.split()

# Create an empty dictionary
frequency = {}

# Count the frequency of each word
for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

# Sort the words alphabetically
for word in sorted(frequency):
    print(f"{word}:{frequency[word]}")
