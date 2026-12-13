# Project: ATM Simulation
# What it does: Works like a simple ATM. The user can check balance,
# deposit and withdraw money.
#
# How it works (step by step):
# 1. The account starts with Rs. 5000, and the PIN is 1234.
# 2. The user gets 3 tries to enter the PIN. After 3 wrong tries,
#    the card is blocked.
# 3. With the correct PIN, the menu appears: check balance, deposit,
#    withdraw, exit.
# 4. Deposit adds money. Withdraw removes money, but only if there is
#    enough balance.
# 5. The menu keeps showing until the user chooses 4 to exit.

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
