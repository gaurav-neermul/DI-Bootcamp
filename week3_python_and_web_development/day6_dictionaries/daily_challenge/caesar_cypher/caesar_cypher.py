# Instructions
# In cryptography, a Caesar cipher is one of the simplest and most widely known encryption techniques.
# It is a type of substitution cipher in which each letter in the plaintext is replaced by a letter some fixed number of positions down the alphabet.

# For example, with a left shift of 3 –> D would be replaced by A,
# –> E would become B, and so on.

# The method is named after Julius Caesar, who used it in his private correspondence.

# Create a python program that encrypts and decrypts messages with ceasar cypher.
# The user enters the program, and then the program asks him if he wants to encrypt or decrypt, and then execute encryption/decryption on a given message and a given shift.

# Check out this tutorial

# Hint:

# for letter in text:
#     cypher_text += chr(ord(letter) + 3
text = input("Enter your message: ")

choice = input("Do you want to encrypt or decrypt? ").lower()

shift = int(input("Enter shift value: "))

result = ""

for letter in text:

    if letter.isalpha():

        if letter.isupper():
            start = ord('A')
        else:
            start = ord('a')

        position = ord(letter) - start

        if choice == "encrypt":
            new_position = (position - shift) % 26

        elif choice == "decrypt":
            new_position = (position + shift) % 26

        result += chr(new_position + start)

    else:
        result += letter

print("Result:", result)