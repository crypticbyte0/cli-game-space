import random 
import numpy as np 
from colorama import Fore 

balance = 200
slots = [['A' , 'A', 'A'], 
         ['B' , 'B', 'B'], 
         ['C' , 'C', 'C']]

slots = np.array(slots)

def check_for_win(slots):
    reward = {
        "A" : 20,
        "B" : 10,
        "C" : 5
    }

    for index , rows in enumerate(slots):
        if np.all(rows == "A"):
            index = index + 1
            print(f"winning slot: {index}")
            return reward['A']
        elif np.all(rows == 'B'):
            index = index + 1
            print(f"winning slot: {index}")
            return reward['B']
        elif np.all(rows == 'C'):
            index = index + 1 
            print(f"winning slot: {index}")
            return reward['C']
        else:
            return 0


def randomize():
    global slots

    random.shuffle(slots[:,0])
    random.shuffle(slots[:,1])
    random.shuffle(slots[:,2])

def cassino():

    global slots 
    global balance 
    

    print("welcome to CASSINO CLI")
    print("-"*50)

    while True:

        bet = input("enter your bet (press q to quit): ")

        if bet.lower() == 'q':
            print(f"your balance : {balance}")
            print("-"*50)
            break
        elif not bet.isdigit():
            print("invalid input\n")
        elif balance == 0:
            print("your balance is 0")
            break
        elif int(bet) > balance:
            print("bet is greater than balance")
            print(f"your balance : {balance}")
        else:
            randomize()
            print(slots , '\n')
            result = check_for_win(slots)

            if result == 20:
                earnings = 20*int(bet)
                balance = balance + earnings
                print(f"you have earned {earnings}")
            if result == 10:
                earnings = 10*int(bet)
                balance = balance + earnings
                print(f"you have earned {earnings}")
                
            elif result == 5:
                earnings = 5*int(bet)
                balance = balance + earnings 
                print(f"you have earned {earnings}")
               
            else:
                balance -= int(bet) 

            print(f"your balance : {balance} \n")



        
    

    
