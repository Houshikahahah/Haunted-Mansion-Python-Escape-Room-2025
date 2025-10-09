# Ballroom_Key4

# Players to guess the code from the riddle before developing the code
# Requirement 1: Guess the code
code = "1674"

# Requirement 2: While loop
while True:
    guess = input("Enter the 4 digits: ")
    
    # Requirement 3: Input validation
    if (len(guess) != 4) or (guess.isdigit == False):
        print("Invalid input. Try again.")
        continue
    
    # Requirement 4: Appropriate messages 
    if guess == code:
        print("{} is correct. The locket springs open and Margaret's soul is now freed.".format(guess))
        break
    elif guess != code:
        print("{} is incorrect. The ghostly music falters. Try again.".format(guess))
        continue

    