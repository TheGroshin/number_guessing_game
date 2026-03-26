import sys
import random

print('Time to begin the number guessing game!')
print()
print('You have Three(3) tries to guess correctly between 1 and 10!')
print()
print("Please type 'exit' to close the program.")
print()

random_number_gen = random.randint(1, 10)
guesses = 3

while guesses != 0:
    user_answer = input("Please input your guess: ")

    if user_answer == 'exit':
        print("Closing program now.")
        sys.exit()

    if int(user_answer) == random_number_gen:
        print("You got it!")
        print("Closing program now.")
        sys.exit()
    elif int(user_answer) != random_number_gen:
        print("Nope, you need to guess again!")
        if int(user_answer) > random_number_gen:
            print("The number you guessed is too high!")
        else:
            print("The number you guessed is too low!")
        guesses -= 1
        print(f"Guesses left: {guesses}")
        if guesses == 0:
            print(f"The number wasn't guessed. The number was: {random_number_gen}")
            print("Thanks for playing!")