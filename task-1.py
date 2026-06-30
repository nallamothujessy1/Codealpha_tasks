# TASK 1: Hangman Game
# RULES:
# Use a predefined list of 5 words.
# Randomly select one word.
# Player guesses one letter at a time.
# Maximum 6 incorrect guesses.
# If all letters are guessed, the player wins.
# If 6 incorrect guesses are used, the player loses.

# random using
import random

# Predefined list of words
words = ["python", "apple", "tiger", "house", "music"]

# Randomly choose a word
secret_word = random.choice(words)

# Create blanks
guessed_word = ["_"] * len(secret_word)

# Store guessed letters
guessed_letters = []

# Number of wrong attempts
wrong_guesses = 0
max_guesses = 6

print(" Welcome to Hangman!")

# while loop using
while wrong_guesses < max_guesses and "_" in guessed_word:

    print("\nWord:", " ".join(guessed_word))
    print("Wrong guesses left:", max_guesses - wrong_guesses)

    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter!")# if-else condition using
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct guess!")

        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                guessed_word[i] = guess

    else:
        print("Wrong guess!")
        wrong_guesses += 1

# Result
if "_" not in guessed_word:
    print("\n Congratulations! You guessed the word:", secret_word)
else:
    print("\n Game Over!")
    print("The word was:", secret_word)