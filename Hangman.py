import random

# List of words and their hints
words = [
    ("python", "A popular programming language."),
    ("computer", "An electronic device used for computing."),
    ("hangman", "The name of this word guessing game."),
    ("program", "A set of instructions written in code."),
    ("keyboard", "An input device used for typing.")
]

# Randomly choose a word and its hint
secret_word, hint = random.choice(words)

# Store guessed letters
guessed_letters = []

# Maximum incorrect guesses
max_attempts = 6
attempts_left = max_attempts

print("=" * 50)
print("🎮        Welcome to Hangman Game")
print("=" * 50)
print("Guess the word one letter at a time.")
print(f"The word has {len(secret_word)} letters.")
print(f"You have {max_attempts} incorrect guesses.")
print("💡 A hint will be revealed after 3 incorrect guesses.")
print("=" * 50)

while attempts_left > 0:

    # Display the current progress
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check if player has guessed the word
    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word!")
        print("The word was:", secret_word.capitalize())
        break

    # Get player's guess
    guess = input("Enter a letter: ").lower().strip()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter a single alphabet letter.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in secret_word:
        print("✅ Correct!")
    else:
        attempts_left -= 1
        print("❌ Incorrect guess.")
        print(f"Attempts left: {attempts_left}")

        # Show hint after 3 incorrect guesses
        if attempts_left == 3:
            print("\n💡 HINT:", hint)

# If player runs out of attempts
if attempts_left == 0:
    print("\n💀 Game Over!")
    print("The correct word was:", secret_word.capitalize())

print("\nThanks for playing! 👋")