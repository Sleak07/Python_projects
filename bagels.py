NUM_DIGITS: int = 3
MAX_GUESSES: int = 3


def main():
    while True:
        # secret number player needs to guess
        secretNUM = getSecretNum()
        print("I have thought up a number ")
        print(f"You have {MAX_GUESSES} guesses to get")

        numGuesses = 1
        while numGuesses <= MAX_GUESSES:
            guess = ""
        # keep loop until right guess
        while len(guess) != NUM_DIGITS or not guess.isdecimal():
            print(f"Guess #{numGuesses}: ")
            guess = input("> ")

        clues = getClues(guess, secretNUM)
        print(clues)
        numGuesses += 1
