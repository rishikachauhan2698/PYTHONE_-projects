"""import random
secret_number = random.randint(1, 100)

attempts = 0
print("Welcome to the Number Guessing Game! I'm thinking of a number between 1 and 100.")

while True:
    guess = input("Enter your guess: ")
    guess = int(guess)
    attempts = attempts + 1 

    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print(f"Congratulations! You've guessed the number {secret_number} in {attempts} attempts.")
        break
    """

import random

class NumberGuessingGame:
    def __init__(self):
        self.secret_number = random.randint(1, 100)
        self.attempts = 0
        self.won = False

    def make_guess(self, guess):

        guess = int(guess)
        self.attempts = self.attempts + 1

        if guess < self.secret_number:
            return {"status": "low", "message": "Too low! Try again.", "attempts": self.attempts}
        elif guess > self.secret_number:
            return {"status": "high", "message": "Too high! Try again.", "attempts": self.attempts}

        else:
            self.won = True
            return {"status": "won", "message": f"Congratulations! You guessed {self.secret_number} in {self.attempts} attempts.", "attempts": self.attempts}

    def reset(self):

        self.__init__()    
