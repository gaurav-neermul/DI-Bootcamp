# Exercise 3: Add Your Own Birthday
# Instructions
# Add this new code: before asking the user to input a person’s name to look up, ask the user to add a new birthday:
# Ask the user for a person’s name – store it in a variable.
# Ask the user for this person’s birthday (in the format “YYYY/MM/DD”) - store it in a variable.
# Now add this new data into your dictionary.
# Make sure that if the user types any name that exists in the dictionary – including the name that he entered himself – the corresponding birthday is found and displayed.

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

print("\nAdd a new birthday!")

new_name = input("Enter the person's name: ").strip().title()
new_birthday = input("Enter the person's birthday (YYYY/MM/DD): ")

birthdays[new_name] = new_birthday

print("\nYou can now look up birthdays!")

name = input("Enter a person's name: ").strip().title()

if name in birthdays:
    print(name + "'s birthday is " + birthdays[name])
else:
    print("Sorry, we don't have the birthday information for " + name)