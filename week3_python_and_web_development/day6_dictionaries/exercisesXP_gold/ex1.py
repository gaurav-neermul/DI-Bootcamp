# Exercise 1: Birthday Look-up
# Instructions
# Create a variable called birthdays. Its value should be a dictionary.
# Initialize this variable with birthdays of 5 people of your choice. For each entry in the dictionary, the key should be the person’s name, and the value should be their birthday. Tip : Use the format “YYYY/MM/DD”.
# Print a welcome message for the user. Then tell them: “You can look up the birthdays of the people in the list!”“
# Ask the user to give you a person’s name and store the answer in a variable.
# Get the birthday of the name provided by the user.
# Print out the birthday with a nicely-formatted message.

birthdays = {
    "Alice": "1998/05/12",
    "Bob": "2000/11/23",
    "Charlie": "1995/03/17",
    "David": "2002/08/09",
    "Emma": "1999/12/30"
}

print("welcome to the birthday look up")
print("You can look up the birthdays of the people in the list")

name= input("Enter a person's name: ")
if name in birthdays:
    print(name + "'s birthday is " + birthdays[name])
else:
    print("Sorry, we don't have the birthday of " + name + ".")