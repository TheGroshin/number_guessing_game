import sys
import random

print('Time to begin the number guessing game!')
print('You have Three(3) tries to guess correctly!')
print("Please type 'exit' to close the program.")

while True:
    user_answer = input("Please input your guess: ")

    if user_answer == 'exit':
        print("Closing program now.")
        sys.exit()