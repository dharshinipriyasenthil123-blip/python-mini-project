# Python Mini Projects

Five beginner Python programs. Run any file with `python filename.py`.

---

## 1. Password Strength Checker

Checks a password and tells if it is Weak, Medium or Strong.

**File:** `password_strength_checker.py`

### Code
```python
password = input("Enter a password: ")   # Step 1: ask the user for a password

score = 0   # Step 2: score starts at 0

# Steps 3 and 4: check each rule and add 1 point if it is followed
if len(password) >= 8:                          # rule 1: at least 8 characters
    score += 1
if any(c.islower() for c in password):          # rule 2: has a small letter
    score += 1
if any(c.isupper() for c in password):          # rule 3: has a capital letter
    score += 1
if any(c.isdigit() for c in password):          # rule 4: has a number
    score += 1
if any(not c.isalnum() for c in password):      # rule 5: has a symbol like @ or #
    score += 1

# Step 5: show the score and the strength
print("Score:", score, "out of 5")

if score <= 2:
    print("Weak password")
elif score <= 4:
    print("Medium password")
else:
    print("Strong password")
```

### Output
```
Enter a password: Priya@2026
Score: 5 out of 5
Strong password
```

### Explanation
1. `password = input()` – Gets a password from the user.
2. `score = 0` – Initializes the score to zero.
3. `len(password) >= 8` – Checks whether the password has at least 8 characters.
4. `islower()` – Checks for small letters (a–z).
5. `isupper()` – Checks for capital letters (A–Z).
6. `isdigit()` – Checks for numbers (0–9).
7. `isalnum()` – Checks for symbols using `not`.
8. `any()` – Checks whether at least one character matches the condition.
9. `score += 1` – Adds one point for each rule followed.
10. `print()` – Displays the total score out of 5.
11. `if`, `elif`, `else` – Displays the password strength:
    - 0–2: Weak
    - 3–4: Medium
    - 5: Strong

---

## 2. Password Generator

Creates a random password of the length you choose.

**File:** `password_generator.py`

### Code
```python
import random    # used to pick random characters
import string    # has ready-made lists of letters, digits and symbols

length = int(input("Enter password length: "))   # Step 1: ask for the length

# Step 2: all characters the password can use
characters = string.ascii_letters + string.digits + string.punctuation

password = ""   # Step 3: start with an empty password

# Step 4: repeat once for each character
for i in range(length):
    password += random.choice(characters)    # pick one random character and add it

# Step 5: show the password
print("Your password:", password)
```

### Output
```
Enter password length: 12
Your password: JYynOehtJ;xy
```

### Explanation
1. `import random` – Lets the program pick random values.
2. `import string` – Gives ready-made letters, numbers and symbols.
3. `length = int(input())` – Gets the password length from the user.
4. `int()` – Changes the typed text into a number.
5. `string.ascii_letters` – All small and capital letters.
6. `string.digits` – Numbers 0–9.
7. `string.punctuation` – Symbols like @, # and $.
8. `password = ""` – Starts with an empty password.
9. `for i in range(length)` – Repeats once for each character.
10. `random.choice(characters)` – Picks one random character.
11. `password +=` – Adds the character to the password.
12. `print()` – Displays the final password.
    
Note: The password is different every time you run the program.

---

## 3. Word Guessing Game

The computer picks a secret word and the player guesses it one letter at a time.

**File:** `word_guessing_game.py`

### Code
```python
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
```

### Output
```
Guess the word!
_ _ _ _ _ _
Guess a letter: l
l _ _ _ _ _
Guess a letter: a
l a _ _ _ _
Guess a letter: z
Wrong! Attempts left: 5
l a _ _ _ _
Guess a letter: p
l a p _ _ p
Guess a letter: t
l a p t _ p
Guess a letter: o
You won! The word is laptop
```

### Explanation
1. `import random` – Lets the program pick a random word.
2. `words = [...]` – A list of secret words.
3. `random.choice(words)` – Picks one secret word.
4. `guessed = ["_"] * len(word)` – Makes one blank for each letter.
5. `attempts = 6` – The number of wrong guesses allowed.
6. `while attempts > 0 and "_" in guessed` – Keeps playing until attempts finish or the word is complete.
7. `" ".join(guessed)` – Shows the blanks with spaces between them.
8. `input().lower()` – Gets the letter and changes it to a small letter.
9. `if letter in word` – Checks whether the letter is in the word.
10. `for i in range(len(word))` – Checks every position in the word.
11. `guessed[i] = letter` – Fills the letter in its place.
12. `attempts -= 1` – Reduces the attempts after a wrong guess.
13. `if "_" not in guessed` – If no blanks are left, the player wins. Otherwise the player loses.

---

## 4. Slot Machine Game

The player bets coins and the machine spins 3 random symbols.

**File:** `slot_machine.py`

### Code
```python
import random    # used to spin the machine

symbols = ["Cherry", "Lemon", "Bell", "Star", "Seven"]   # symbols on the machine
balance = 100                                            # Step 1: starting coins

print("Slot Machine Game")
print("Starting balance:", balance, "coins")

while balance > 0:                                       # Step 6: play until coins finish
    bet = int(input("\nEnter your bet (0 to quit): "))   # Step 2: ask for a bet

    if bet == 0:                  # player chooses to stop
        break
    if bet > balance:             # cannot bet more than the balance
        print("Not enough balance!")
        continue

    balance -= bet                                        # Step 3: take the bet from the balance
    result = [random.choice(symbols) for i in range(3)]   # Step 4: spin 3 random symbols
    print(" | ".join(result))

    # Step 5: check the result and give the prize
    if result[0] == result[1] == result[2]:               # all 3 match
        balance += bet * 5
        print("Jackpot! You win", bet * 5, "coins")
    elif result[0] == result[1] or result[1] == result[2] or result[0] == result[2]:   # any 2 match
        balance += bet * 2
        print("Two match! You win", bet * 2, "coins")
    else:
        print("No match. You lose")

    print("Balance:", balance, "coins")

print("\nGame over. Final balance:", balance, "coins")
```

### Output
```
Slot Machine Game
Starting balance: 100 coins

Enter your bet (0 to quit): 20
Lemon | Lemon | Star
Two match! You win 40 coins
Balance: 120 coins

Enter your bet (0 to quit): 10
Bell | Seven | Lemon
No match. You lose
Balance: 110 coins

Enter your bet (0 to quit): 0

Game over. Final balance: 110 coins
```

### Explanation
1. `import random` – Lets the machine pick random symbols.
2. `symbols = [...]` – The symbols on the machine.
3. `balance = 100` – The starting coins.
4. `while balance > 0` – Keeps the game running while coins remain.
5. `int(input())` – Gets the bet as a number.
6. `if bet == 0: break` – Quits the game.
7. `if bet > balance: continue` – Stops a bet bigger than the balance and asks again.
8. `balance -= bet` – Takes the bet from the balance.
9. `random.choice(symbols) for i in range(3)` – Spins 3 random symbols.
10. `" | ".join(result)` – Shows the symbols with a bar between them.
11. `result[0] == result[1] == result[2]` – All 3 match: the player wins bet × 5.
12. `elif` – Any 2 match: the player wins bet × 2.
13. `else` – No match: the player loses the bet.
14. `print("Balance:")` – Shows the balance after each spin.

Note: The symbols are different every time you play.

---

## 5. ATM Simulation

Works like a simple ATM where the user can check balance, deposit and withdraw money.

**File:** `atm_simulation.py`

### Code
```python
balance = 5000          # Step 1: starting money in the account
correct_pin = "1234"    # Step 1: the correct PIN
attempts = 3            # Step 2: PIN attempts allowed
logged_in = False       # becomes True when the PIN is correct

# Step 2: PIN check
while attempts > 0:
    pin = input("Enter your PIN: ")
    if pin == correct_pin:
        logged_in = True
        break
    attempts -= 1
    print("Wrong PIN. Attempts left:", attempts)

if not logged_in:
    print("Card blocked.")
else:
    while True:                       # Step 5: keep showing the menu until exit
        # Step 3: the menu
        print("\n1. Check balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            print("Balance: Rs.", balance)
        elif choice == "2":
            amount = int(input("Enter deposit amount: "))
            balance += amount                              # Step 4: add money
            print("Deposited. New balance: Rs.", balance)
        elif choice == "3":
            amount = int(input("Enter withdrawal amount: "))
            if amount > balance:                           # cannot withdraw more than balance
                print("Insufficient balance")
            else:
                balance -= amount                          # Step 4: remove money
                print("Please collect your cash. New balance: Rs.", balance)
        elif choice == "4":
            print("Thank you for using the ATM")
            break
        else:
            print("Invalid option")
```

### Output
```
Enter your PIN: 1111
Wrong PIN. Attempts left: 2
Enter your PIN: 1234

1. Check balance
2. Deposit
3. Withdraw
4. Exit
Choose an option: 1
Balance: Rs. 5000

1. Check balance
2. Deposit
3. Withdraw
4. Exit
Choose an option: 2
Enter deposit amount: 1000
Deposited. New balance: Rs. 6000

1. Check balance
2. Deposit
3. Withdraw
4. Exit
Choose an option: 3
Enter withdrawal amount: 500
Please collect your cash. New balance: Rs. 5500

1. Check balance
2. Deposit
3. Withdraw
4. Exit
Choose an option: 4
Thank you for using the ATM
```

### Explanation
1. `balance = 5000` – The starting money in the account.
2. `correct_pin = "1234"` – The correct PIN.
3. `attempts = 3` – The number of PIN tries allowed.
4. `logged_in = False` – Becomes `True` when the PIN is correct.
5. `while attempts > 0` – Asks for the PIN until the attempts finish.
6. `break` – Stops the PIN loop when the PIN is correct.
7. `if not logged_in` – Blocks the card after 3 wrong tries.
8. `while True` – Shows the menu again and again.
9. `choice = input()` – Gets the menu option from the user.
10. `if`, `elif` – Runs the option the user chose.
11. `balance += amount` – Adds money for a deposit.
12. `balance -= amount` – Removes money for a withdrawal.
13. `amount > balance` – Shows "Insufficient balance" if the money is not enough.
14. `break` (option 4) – Exits the ATM.
