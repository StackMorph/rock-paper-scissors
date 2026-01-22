import random

choice = ('r' , 'p' , 's')
emoji ={'r':'🪨', 'p':'📄','s':'✂' }


while True:
    user_choice = input( "Rock,paper,Scissors?? (r/p/s):").lower()
    if user_choice not in choice:
         print( "Invalid Choice" ) 
         continue
    
    computer_choice = random.choice(choice)


    print (f'You chose {emoji[user_choice]}')
    print (f'computer Chose {emoji[computer_choice]}' )

    if user_choice == computer_choice:
        print("TIE")

    elif (
        (user_choice == 'r' and computer_choice == 's') or
        (user_choice == "p" and computer_choice == 'r') or
        (user_choice == 's' and computer_choice == 'p')) :
        print("YOU WIN")

    else:
        print("YOU loose")
        break

