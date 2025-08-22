# Rovk Paper Scissors Game

import random

ch = ["rock", "paper", "scissors"]

while True:
    comp = random.choice(ch)
    user = input("Enter your choice (rock, paper, scissors): ").lower()
    if user == comp:
        print("It is a tie")
    elif (user == "rock" and comp == "scissors") or      (user == "paper" and comp == "rock") or  (user == "scissors" and comp == "paper"):
        print(f"You win! ")
        print(comp)
    else:
        print("computer wins!")
        print(comp)
    
    choice = input("Do you want to play again? (yes/no): ").lower()
    if choice.lower() == "no":
        print("Thanks for playing!")
    break