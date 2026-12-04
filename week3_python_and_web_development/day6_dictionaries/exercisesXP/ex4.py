# 🌟 Exercise 4: Disney Characters
# Key Python Topics:

# Looping with indexes
# Dictionary creation
# Sorting


# Instructions
# You are given a list of Disney characters. Create three dictionaries based on different patterns as shown below:



# Character List:

# users = ["Mickey", "Minnie", "Donald", "Ariel", "Pluto"]


# Expected Results:

# 1. Create a dictionary that maps characters to their indices:

# {"Mickey": 0, "Minnie": 1, "Donald": 2, "Ariel": 3, "Pluto": 4}


# 2. Create a dictionary that maps indices to characters:

# {0: "Mickey", 1: "Minnie", 2: "Donald", 3: "Ariel", 4: "Pluto"}


# 3. Create a dictionary where characters are sorted alphabetically and mapped to their indices:

# {"Ariel": 0, "Donald": 1, "Mickey": 2, "Minnie": 3, "Pluto": 4}

users = ["Mickey", "Minnie", "Donald", "Ariel", "Pluto"]

dictionary1 = {}
dictionary2 = {}
dictionary3 = {}

for i in range(len(users)):
    dictionary1[users[i]] = i

for i in range(len(users)):
    dictionary2[i] = users[i]

sorted_users = sorted(users)

for i in range(len(sorted_users)):
    dictionary3[sorted_users[i]] = i

print("Dictionary 1:", dictionary1)
print("Dictionary 2:", dictionary2)
print("Dictionary 3:", dictionary3)