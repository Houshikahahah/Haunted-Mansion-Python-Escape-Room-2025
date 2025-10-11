# Players to guess the code from the riddle before developing the code
# Requirement 1: Guess the code
def clue1():
  perfectsquares = [1,4,9]
  firstdigit = min(perfectsquares)
  return firstdigit

import math
def clue2():
  n1 = math.factorial(clue1())
  # hypotenuse = 5
  n2 = 5

  seconddigit = n1 + n2

  return seconddigit

def clue3():
  oddnumbers = [1,3,5,7,9]
  n3 = oddnumbers[2]

  primenumbers = [2,3,5,7]
  n4 = primenumbers[0]

  thirddigit = n3 + n4

  return thirddigit

def clue4():
  compositenumbers = [4,6,8,9]
  fourthdigit = min(compositenumbers)

  return fourthdigit

def clue5():
  binary = "10010"
  decimal = int(binary,2)
  digits = [clue1(), clue2(), clue3(), clue4()]

  if sum(digits) == decimal:
    return True
  else:
    print("The digits are incorrect.")
    return False

code = "1674"

# Requirement 2: While loop
while clue5() == True:
    guess = input("Enter the 4 digits: ")
   
    # Requirement 3: Input validation
    if (len(guess) != 4) or (guess.isdigit() == False):
        print("Invalid input. Try again.")
        continue
   
    # Requirement 4: Appropriate messages
    if guess == code:
        print("{} is correct. The locket springs open and Margaret's soul is now freed.".format(guess))
        break
    elif guess != code:
        print("{} is incorrect. The ghostly music falters. Try again.".format(guess))
        continue

