# Ask the user for their birthdate (specify the format, for example: DD/MM/YYYY).
# Display a little cake as seen below:
#        ___iiiii___
#       |:H:a:p:p:y:|
#     __|___________|__
#    |^^^^^^^^^^^^^^^^^|
#    |:B:i:r:t:h:d:a:y:|
#    |                 |
#    ~~~~~~~~~~~~~~~~~~~

# The number of candles on the cake should be the last number of the users age, if they are 53, then add 3 candles.

# Bonus : If they were born on a leap year, display two cakes !

# datetime module

# from datetime import datetime, date

# birthdate = input("Enter your birthdate (DD/MM/YYYY): ")
# birthdate = datetime.strptime(birthdate, "%d/%m/%Y").date()

# today = date.today()

# age = today.year - birthdate.year

# if (today.month, today.day) < (birthdate.month, birthdate.day):
#     age -= 1

# candles = age % 10

# if birthdate.year % 400 == 0 or (birthdate.year % 4 == 0 and birthdate.year % 100 != 0):
#     number_of_cakes = 2
# else:
#     number_of_cakes = 1

# cake = [
#     "      |:H:a:p:p:y:|",
#     "    __|___________|__",
#     "   |^^^^^^^^^^^^^^^^^|",
#     "   |:B:i:r:t:h:d:a:y:|",
#     "   |                 |",
#     "   ~~~~~~~~~~~~~~~~~~~"
# ]

# candle_line = "       ___" + "i" * candles + "___"

# print("\nYour age:", age)

# for i in range(number_of_cakes):
#     print(candle_line)
#     for line in cake:
#         print(line)


# using map func

# today = input("Enter today's date (DD/MM/YYYY): ")
# birthdate = input("Enter your birthdate (DD/MM/YYYY): ")

# today_day, today_month, today_year = map(int, today.split("/"))
# birth_day, birth_month, birth_year = map(int, birthdate.split("/"))

# age = today_year - birth_year

# if (today_month, today_day) < (birth_month, birth_day):
#     age -= 1

# candles = age % 10

# if birth_year % 400 == 0 or (birth_year % 4 == 0 and birth_year % 100 != 0):
#     number_of_cakes = 2
# else:
#     number_of_cakes = 1

# cake = [
#     "      |:H:a:p:p:y:|",
#     "    __|___________|__",
#     "   |^^^^^^^^^^^^^^^^^|",
#     "   |:B:i:r:t:h:d:a:y:|",
#     "   |                 |",
#     "   ~~~~~~~~~~~~~~~~~~~"
# ]

# candle_line = "       ___" + "i" * candles + "___"

# print("\nYour age:", age)

# for i in range(number_of_cakes):
#     print(candle_line)
#     for line in cake:
#         print(line)

# basic vers

today = input("Enter today's date (DD/MM/YYYY): ")
birthdate = input("Enter your birthdate (DD/MM/YYYY): ")

today = today.split("/")
today_day = int(today[0])
today_month = int(today[1])
today_year = int(today[2])

birthdate = birthdate.split("/")
birth_day = int(birthdate[0])
birth_month = int(birthdate[1])
birth_year = int(birthdate[2])

age = today_year - birth_year

if today_month < birth_month:
    age -= 1
elif today_month == birth_month and today_day < birth_day:
    age -= 1

candles = age % 10

if birth_year % 400 == 0 or (birth_year % 4 == 0 and birth_year % 100 != 0):
    number_of_cakes = 2
else:
    number_of_cakes = 1

cake = [
    "      |:H:a:p:p:y:|",
    "    __|___________|__",
    "   |^^^^^^^^^^^^^^^^^|",
    "   |:B:i:r:t:h:d:a:y:|",
    "   |                 |",
    "   ~~~~~~~~~~~~~~~~~~~"
]

candle_line = "       ___" + "i" * candles + "___"

print("\nYour age:", age)

for i in range(number_of_cakes):
    print(candle_line)
    for line in cake:
        print(line)
