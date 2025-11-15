import random
computer_number = random.randint(1, 9)
user_guess = int(input("Guess a number between 1 and 9: "))
while user_guess != computer_number:
    print("Wrong guess. Try again!")
    user_guess = int(input("Guess a number between 1 and 9: "))
else:
    print("Congratulations! You guessed it right.")
