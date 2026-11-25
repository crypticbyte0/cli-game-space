import questionary as que
import random 

def Game():

    print('''
GAME EXPLAINED 
--------------------------------------
alias : 

rock - r 
paper - p
scissor - s

    ''')

    choice = ["rock" , "scissor" , "paper"]
    computers_choice = random.choice(choice)
    myChoice = que.text("rock(r)/paper(p)/scissor(s) (q to exit)").ask()





Game()
