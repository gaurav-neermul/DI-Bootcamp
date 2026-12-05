# Exercise 2: Birthdays Advanced
# Instructions
# Before asking the user to input a person’s name print out all of the names in the dictionary.
# If the person that the user types is not found in the dictionary, print an error message (“Sorry, we don’t have the birthday information for <person’s name>”)

birthdays = {
    "Alice": "1998/05/12",
    "Bob": "2000/11/23",
    "Charlie": "1995/03/17",
    "David": "2002/08/09",
    "Emma": "1999/12/30"
}

print("Welcome to the Birthday Look-up!")

print("\nHere are the people in the list:")

for name in birthdays:
    print(name)

print("\nYou can look up the birthdays of the people in the list!")

name = input("\nEnter a person's name: ").strip().title()

if name in birthdays:
    print(name + "'s birthday is " + birthdays[name])
else:
    print("Sorry, we don't have the birthday information for " + name)