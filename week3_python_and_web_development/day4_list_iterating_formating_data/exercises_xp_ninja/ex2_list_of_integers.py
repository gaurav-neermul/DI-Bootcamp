# Exercise 2 : List of integers
# Instructions
# Given a list of 10 integers to analyze. For example:

#     [3, 47, 99, -80, 22, 97, 54, -23, 5, 7] 
#     [44, 91, 8, 24, -6, 0, 56, 8, 100, 2] 
#     [3, 21, 76, 53, 9, -82, -3, 49, 1, 76] 
#     [18, 19, 2, 56, 33, 17, 41, -63, -82, 1]


# 1. Store the list of numbers in a variable.
numbers = [3, 47, 99, -80, 22, 97, 54, -23, 5, 7] 
# 2. Print the following information:
# a. The list of numbers – printed in a single line
print(f"List of the numbers originally: {numbers}")
# b. The list of numbers – sorted in descending order (largest to smallest)
print(f"Descending order: {sorted(numbers, reverse=True)}")
print(f"Ascending order: {sorted(numbers, reverse=False)}")
# c. The sum of all the numbers
print(f"sum of the numbers: {sum(numbers)}")
# 3. A list containing the first and the last numbers.
print(f"The first and the last numbers are: [{numbers[0]}, {numbers[-1]}]")
# 4. A list of all the numbers greater than 50.
greater_than_50 = []
for i in numbers:
    if i > 50:
        greater_than_50.append(i)
print(f"numbers greater than 50: {greater_than_50}")
        
# 5. A list of all the numbers smaller than 10.
less_than_10 = []
for i in numbers:
    if i < 10:
        less_than_10.append(i)
print(f"numbers less than 10 {less_than_10}")
# 6. A list of all the numbers squared – eg. for [1, 2, 3] you would print “1 4 9”.
sqr = []
for i in numbers:
    n = i**2
    sqr.append(n)
print(f"squared numbers are: {sqr}")
# 7. The numbers without any duplicates – also print how many numbers are in the new list.
unique_num = list(set(numbers))
print(f"list of number without duplicate: {unique_num}")
print(f"number of unique elements {len(unique_num)}")
# 8. The average of all the numbers.
print(f"Average: {sum(numbers)/len(numbers)}")
# 9. The largest number.
print(f"The largest number is {max(numbers)}")
# 10.The smallest number.
print(f"The smallest number is {min(numbers)}")
# 11. Bonus: Find the sum, average, largest and smallest number without using built in functions.

# finding the sum
total = 0
length = len(numbers)
largest = numbers[0]
smallest = numbers[0]

for n in numbers:
    # sum
    total+=n
    
    # avg
    avg = total / length
    
    # largest
    if n > largest:
        largest = n
        
    # smallest
    if n < smallest:
        smallest = n
print(f"Sum: {total}")
print(f"Average: {avg}")
print(f"Largest: {largest}")
print(f"Smallest: {smallest}")



# 12. Bonus: Instead of using pre-defined lists of numbers, ask the user for 10 numbers between -100 and 100. Ask the user for an integer between -100 and 100 – repeat this question 10 times. Each number should be added into a variable that you created earlier.
numbers_2 = []

# for i in range(10):
#     while True:
#         n =int(input("Enter a number between -100 and 100"))
#         if -100 <= n <=100:
#             numbers_2.append(n)
#             break
#         else:
#             print("Invalid number, Try again")
# print(f"Your numbers: {numbers_2}")    


# 13. Bonus: Instead of asking the user for 10 integers, generate 10 random integers yourself. Make sure that these random integers are between -100 and 100.
# import random 
# numbers_3  = []
# for i in range(10):
#     n = random.randint(-100,100)
#     numbers_3.append(n)
# print(f"Random numbers: {numbers_3}")

# 14. Bonus: Instead of always generating 10 integers, let the amount of integers also be random! Generate a random positive integer no smaller than 50.
import random

numbers = []

amount = random.randint(50, 100)

for i in range(amount):
    n = random.randint(-100, 100)
    numbers.append(n)

print("Amount of numbers:", amount)
print("Random numbers:", numbers)
