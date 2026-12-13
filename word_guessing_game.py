# Project: Word Guessing Game
# What it does: The computer picks a secret word. The player guesses it letter by letter.
#
# How it works (step by step):
# 1. The computer picks a secret word from a list.
# 2. It shows blanks, one for each letter: _ _ _ _ _ _
# 3. The player gets 6 wrong attempts.
# 4. The player guesses a letter. If it is in the word, it is filled
#    in every place it appears.
# 5. If it is not in the word, the player loses 1 attempt.
# 6. The game stops when all letters are found (win) or attempts reach 0 (lose).

import random    # used to pick a random word

words = ["python", "laptop", "coding", "github", "network"]   # word list

word = random.choice(words)        # Step 1: computer picks a secret word
guessed = ["_"] * len(word)        # Step 2: blanks for each letter
attempts = 6                       # Step 3: wrong guesses allowed

print("Guess the word!")

# Step 6: keep playing until attempts finish or the word is complete
while attempts > 0 and "_" in guessed:
    print(" ".join(guessed))                      # show the current progress
    letter = input("Guess a letter: ").lower()    # Step 4: take the player's guess

    if letter in word:
        for i in range(len(word)):                # fill the letter in every place it appears
            if word[i] == letter:
                guessed[i] = letter
    else:
        attempts -= 1                             # Step 5: wrong guess loses one attempt
        print("Wrong! Attempts left:", attempts)

# Show the final result
if "_" not in guessed:
    print("You won! The word is", word)
else:
    print("You lost. The word was", word)
