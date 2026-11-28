import questionary 
from rock_paper_scissor import Game 
from cassino import cassino
from dice import Dice


print('''
welcome to games
------------------------------------------------------------
''')
while True:
    game = questionary.select("what do you wanna play ? (press q to exit) " , choices=['rock paper scissor' , 'dice' , 'cassino' , 'exit']).ask()
    
    if game == "rock paper scissor":
        Game()
    elif game == 'exit':
        break
        
    


