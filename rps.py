 #Refactoring in progress

import random

ROCK = 'r'
SCISSORS = 's'
PAPER = 'p'


emoji ={ROCK:'🪨', PAPER:'📄',SCISSORS:'✂' }
choice = tuple(emoji.keys())

def get_user_choice():

    while True:
        user_choice = input( "Rock,paper,Scissors?? (r/p/s):").lower()
        if user_choice  in choice:
             return user_choice
        else:
            print("Invalid choice")

def display_choice(user_choice, computer_choice ):
    print (f'You chose {emoji[user_choice]}')
    print (f'computer Chose {emoji[computer_choice]}' )




def determine_winner(user_choice, computer_choice ):

    if user_choice == computer_choice:
        print("TIE")

    elif (
        (user_choice == ROCK  and computer_choice == SCISSORS) or
        (user_choice == PAPER and computer_choice == ROCK) or
        (user_choice == SCISSORS and computer_choice == PAPER)) :
        print("YOU WIN")

    else:
        print("YOU loose")



def play_game():
    while True:
        user_choice = get_user_choice()

        computer_choice = random.choice(choice)

        display_choice(user_choice,computer_choice)
        determine_winner(user_choice,computer_choice)

        should_continue = input("Continue? (y/n):" ).lower()
        if should_continue == 'n':
             break







play_game()

