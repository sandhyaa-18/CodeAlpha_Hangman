
import random

# List of predefined words
words = ["python", "computer", "program", "student", "developer"]

# Select a random word
word = random.choice(words)

# Variables
guessed_letters = []
incorrect_guesses = 0
max_attempts = 6

print("================================")
print("       WELCOME TO HANGMAN")
print("================================")
print("Guess the word one letter at a time!")
print("You have 6 incorrect guesses.\n")

# Main game loop
while incorrect_guesses < max_attempts:

    # Display the hidden word
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word)

    # Check winning condition
    if all(letter in guessed_letters for letter in word):
        print("Congratulations! You won!")
        print("The word was:", word)
        break

    print("Incorrect guesses:", incorrect_guesses)
    guess = input("Enter a letter: ").lower().strip()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.\n")
        continue

    # Check repeated guesses
    if guess in guessed_letters:
        print("You already guessed this letter!\n")
        continue

    guessed_letters.append(guess)

    # Check the guessed letter
    if guess in word:
        print("Correct guess!\n")
    else:
        incorrect_guesses += 1
        print("Wrong guess!\n")

else:
    print("Game Over!")
    print("The correct word was:", word)

print("\nThank you for playing Hangman!")
