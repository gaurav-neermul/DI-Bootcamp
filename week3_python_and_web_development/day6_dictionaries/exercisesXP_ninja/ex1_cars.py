# Exercise 1 : Cars
# Instructions
# Copy the following string into your code: "Volkswagen, Toyota, Ford Motor, Honda, Chevrolet".
# Convert it into a list using Python (don’t do it by hand!).
# Print out a message saying how many manufacturers/companies are in the list.
# Print the list of manufacturers in reverse/descending order (Z-A).
# Using loops or list comprehension:
# Find out how many manufacturers’ names have the letter ‘o’ in them.
# Find out how many manufacturers’ names do not have the letter ‘i’ in them.

# Bonus: There are a few duplicates in this list:["Honda","Volkswagen", "Toyota", "Ford Motor", "Honda", "Chevrolet", "Toyota"]
# Remove these programmatically. (Hint: you can use set to help you).
# Print out the companies without duplicates, in a comma-separated string with no line-breaks (eg. “Acura, Alfa Romeo, Aston Martin, …”), also print out a message saying how many companies are now in the list.

# Bonus: Print out the list of manufacturers in ascending order (A-Z), but reverse the letters of each manufacturer’s name.

cars = "Volkswagen, Toyota, Ford Motor, Honda, Chevrolet"
manufactures = cars.split(", ")
print(manufactures)
print(f"Number of manufactures: {len(manufactures)}")

manufactures.sort(reverse=True)
print(f"manufactures in descending order: {manufactures}")

count_o = 0
for manufacturer in manufactures:
    if "o" in manufacturer.lower():
        count_o += 1
        
print(f"Manufacturer containing the letter 'o': {count_o}")

count_i = 0
for manufacturer in manufactures:
    if "i" not in manufacturer.lower():
        count_i +=1
print(f"Manufacturers not having 'i': {count_i}")

new_cars = ["Honda","Volkswagen", "Toyota", "Ford Motor", "Honda", "Chevrolet", "Toyota"]

unique_manufacturers = list(set(new_cars))

unique_manufacturers.sort()

print("\nCompanies without duplicates:")
print(", ".join(unique_manufacturers))

print("Number of companies without duplicates:", len(unique_manufacturers))

manufacturers_ascending = sorted(manufacturers)

reversed_names = []

for manufacturer in manufacturers_ascending:
    reversed_names.append(manufacturer[::-1])

print("\nManufacturers in ascending order with reversed names:")
print(reversed_names)