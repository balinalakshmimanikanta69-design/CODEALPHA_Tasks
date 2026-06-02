import random
# List of words
words = ["python", "laptop", "mobile", "camera", "developer","book","alias","anteaana"]

# Randomly choose a word
secret_word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_wrong = 6

print("🎮 Welcome to Hangman Game!")

while wrong_guesses < max_wrong:

    display_word = ""

    # Display guessed letters
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check if word completed
    if "_" not in display_word:
        print("Congratulations! You guessed the word.")
        break

    guess = input("Enter a letter: ").lower()

    # Avoid repeated guesses
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue
    guessed_letters.append(guess)

    # Check correct or wrong
    if guess not in secret_word:
        wrong_guesses += 1
        print("Wrong guess")
        print("Remaining chances:", max_wrong - wrong_guesses)

# Game over
if wrong_guesses == max_wrong:
    print("\n Game Over!")
    print("The word was:", secret_word)