"""
Rock Paper Scissors Game
--Input from user and computer
--Compare the input and declare the winner
--computer input is generated randomly
--Result printed on the screen

Cases:
A = Rock
Rock - Paper - Paper wins
Rock - Scissors - Rock wins
Rock - Rock - Tie

B = Paper
Paper - Rock - Paper wins
Paper - Scissors - Scissors wins
Paper - Paper - Tie

C = Scissors
Scissors - Rock - Rock wins
Scissors - Paper - Scissors wins
Scissors - Scissors - Tie

"""

import random

def user_choice():
    print("Enter your choice: ")
    print("A = Rock")
    print("B = Paper")
    print("C = Scissors")
    choice = input("your choice:").upper()

    if choice == "A":
        return "Rock"
    elif choice == "B":
        return "Paper"
    elif choice == "C":
        return "Scissors"
    else:
        print("Invalid Choice.")
        return user_choice()

def computer_choice():
    choices = ["Rock ", "Paper", "Scissors"]
    return random.choice(choices)

user = user_choice()
computer = computer_choice()

print(f"User Choice = {user}, Computer Choice = {computer}")

if user == computer:
    print("It's a Tie!")

elif user == "Rock":
    if computer == "Paper":
        print("Paper Covers Rock! Computer Wins!")
    else:
        print("Rock Smashes Scissors! User Wins!")

elif user == "Paper":
    if computer == "Scissors":
        print("Scissors Cuts Paper! Computer Wins!")
    else:
        print("Paper Covers Rock! User Wins!")
elif user == "Scissors":
    if computer == "Rock":
        print("Rock Smashes Scissors! Computer Wins!")
    else:
        print("Scissors Cuts Paper! User Wins!")

    
