import random

# Words list
words = ["python", "college", "developer", "computer", "github"]

# Random word select
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Total attempts
attempts = 6

print("================================")
print("        HANGMAN GAME")
print("================================")

while attempts > 0:

    # Display word
    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Attempts Left:", attempts)

    # Win condition
    if "_" not in display:
        print("\n🎉 Congratulations! You Won!")
        break

    # User input
    guess = input("Enter a letter: ").lower()

    # Validation
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Enter only one letter.")
        continue

    # Already guessed
    if guess in guessed_letters:
        print("⚠️ Letter already guessed.")
        continue

    guessed_letters.append(guess)

    # Correct / Wrong
    if guess in word:
        print("✅ Correct Guess!")
    else:
        attempts -= 1
        print("❌ Wrong Guess!")

# Lose condition
if attempts == 0:
    print("\n💀 Game Over!")
    print("Correct Word was:", word)

print("\nThank You For Playing!")