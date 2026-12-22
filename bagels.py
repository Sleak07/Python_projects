import random

NUM_DIGITS: int = 3
MAX_GUESSES: int = 3


def main():
    while True:
        secretNUM = getSecretNum()
        print("I have thought up a number ")
        print(f"You have {MAX_GUESSES} guesses to get")

        numGuesses = 1
        while numGuesses <= MAX_GUESSES:
            guess = ""
