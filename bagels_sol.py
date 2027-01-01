import random


NUM_DIGITS = 3
MAX_GUESSES = 10


def main():
    print(f"I am thinking of a {NUM_DIGITS}-digit number with no repeated digits.")


print("Try to guess what it is.")
print("Here are some clues:")
print("  Pico         One digit is correct but in the wrong position.")
print("  Fermi        One digit is correct and in the right position.")
print("  Bagels       No digit is correct.")

while True:
    secretNum = getSecretNum()
    print("I have thought of a number")
    print(f"you have {MAX_GUESSES} to get it")

    numGuesses = 1
    while numGuesses <= MAX_GUESSES:
        guess = ""
        while len(guess) != NUM_DIGITS or not guess.isdecimal():
            print(f"Guess # {numGuesses}")
            guess = input('>')

        clues = getClues(guess,secretNum)
        print(clues)
        numGuesses += 1
