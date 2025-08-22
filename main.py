#number game
import random 
cguess = random.randint(1,10)
while True:
    user = int(input("Guess a number between 1 and 10: "))
    if user == cguess:
        print("You win!")
        break
    else:
        print("Try again!")