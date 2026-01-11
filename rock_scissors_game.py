import random

def get_choice():
    player_choice=input("Enter a choice (rock,paper,scissor) :")
    options=["rock","paper","scissor"]
    computer_choice=random.choice(options)
    choices={"player":player_choice, "computer":computer_choice}
    return choices

def check_win(player,computer):
    print(f"the player chose {player} and the computer chose {computer}")
    won="You won!"
    lose="You lose!"
    if player==computer:
        return "It's a tie!"
    elif player=="rock":
        if computer=="scissor":
            return won
        else :
            return lose
    elif player=="scissor":
        if computer=="rock":
            return lose
        else :
            return won
    else:
        if computer=="rock":
            return won
        else:
            return lose
        
choices=get_choice()
player=choices["player"]
computer=choices["computer"]

print(check_win(player,computer))