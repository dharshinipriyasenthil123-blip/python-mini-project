# Project: Password Strength Checker
# What it does: Checks a password and tells if it is Weak, Medium or Strong.
#
# How it works (step by step):
# 1. The program asks you to type a password.
# 2. It sets the score to 0.
# 3. It checks 5 rules: 8 or more characters, a small letter,
#    a capital letter, a number, and a symbol.
# 4. Each rule the password follows adds 1 point.
# 5. It prints the score. 0 to 2 is Weak, 3 to 4 is Medium, 5 is Strong.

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
