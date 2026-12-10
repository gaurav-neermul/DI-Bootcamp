
MATRIX_STR = '''
7ir
Tsi
h%x
i ?
sM#
$a 
#t%
'''

# STEP 1: Convert string into a 2D list
matrix = []

for row in MATRIX_STR.strip("\n").split("\n"):
    matrix.append(list(row))


# STEP 2: Read the matrix column by column
decoded_message = ""

previous_was_alpha = False

for column in range(len(matrix[0])):
    for row in range(len(matrix)):

        character = matrix[row][column]

        # STEP 3: Check if character is a letter
        if character.isalpha():
            decoded_message += character
            previous_was_alpha = True

        # STEP 4: Replace symbols with spaces
        else:
            if previous_was_alpha:
                decoded_message += " "
                previous_was_alpha = False


# STEP 5: Remove unnecessary spaces
decoded_message = decoded_message.strip()

print("Decoded message:", decoded_message)

