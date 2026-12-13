# Project: Password Generator
# What it does: Creates a random password of the length the user wants.
#
# How it works (step by step):
# 1. You type the length you want, for example 12.
# 2. The program makes one list of all letters, numbers and symbols.
# 3. It starts with an empty password.
# 4. A loop runs 12 times. Each time it picks one random character
#    and adds it to the password.
# 5. It prints the final password.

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
