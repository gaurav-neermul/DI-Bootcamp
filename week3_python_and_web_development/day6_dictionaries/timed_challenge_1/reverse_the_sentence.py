# "" 
# Reverse the Sentence
# Write a program to reverse the sentence wordwise.

# Input:
# You have entered a wrong domain
# Output:
# domain wrong a entered have You
# a

sentence = input("Enter a sentence: ")

words = sentence.split()

reversed_words = words[::-1]

reversed_sentence = " ".join(reversed_words)

print("Reversed sentence:", reversed_sentence)