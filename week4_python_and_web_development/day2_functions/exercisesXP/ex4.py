# Exercise 4 : Random
# Instructions
# Create a function that accepts a number between 1 and 100 and generates another number randomly between 1 and 100.
# Compare the two numbers, if it’s the same number, display a success message, otherwise show a fail message and display both numbers.
import random

def play(num1):
    
    num2= random.randint(1,100)
    if num1 == num2:
        print(f"YAAAYYYY both numbers are {num1}")
    else:
        print(f"Oopss the numbers are {num1} and {num2}")
num1 = int(input("Enter a number between 1 and 100: "))
if 1 <= num1 <= 100:
    play(num1)
else:
    print("Please enter a number between 1 and 100.")
play(num1)