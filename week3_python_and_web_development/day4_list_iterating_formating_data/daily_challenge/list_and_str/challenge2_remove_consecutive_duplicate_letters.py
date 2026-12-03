# Challenge 2: Remove Consecutive Duplicate Letters


# Key Python Topics:
# input() function
# Strings and string manipulation
# Loops (for or while)
# Conditional statements (if)


# Instructions:
# 1. Ask the user for a string.
# 2. Write a program that processes the string to remove consecutive duplicate letters.

# The new string should only contain unique consecutive letters.
# For example, “ppoeemm” should become “poem” (removes consecutive duplicates like ‘pp’, ‘ee’, and ‘mm’).
# 3. The program should print the modified string.



# Example 1:

# Input:
# user’s word: "ppoeemm"
# Output:
# "poem"


# Example 2:

# Input:
# user’s word: "wiiiinnnnd"
# Output:
# "wind"


# Example 3:

# Input:
# user’s word: "ttiiitllleeee"
# Output:
# "title"


# Example 4:

# Input:
# user’s word: "cccccaaarrrbbonnnnn"
# Output:
# "carbon"


# Notes:
# The final string will not include any consecutive duplicates, but non-consecutive duplicates are allowed.
# Example: In "recursive", the two ‘r’s and two ‘e’s are allowed because they are not consecutive.

word = input("Enter a word: ")

result = ""

for letter in word:
    if len(result) == 0 or letter != result[-1]: 
        result += letter

print("Modified word:", result)


# len(result) == 0	Checks whether the result is empty
# letter != result[-1]: current letter being processed is not equal to the last letter stored in result 
# see programiz for visualisation 

# why 
# len(result) == 0
# suppose we write only  if letter !=  result[-1]
# at the first iteratiom, the result is empty
# therefore result[-1] tries to access the last character of an empty string and python will produce: IndexError: string index out of range