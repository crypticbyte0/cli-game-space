import random 
import readchar 
from colorama import Fore

def produce():
    dice = random.randint(1 , 5)
    return dice 
    

def appendd(listt:list , name:str):
    assert len(listt) == 0, "need empty list"
    num1 = produce()
    num2 = produce()
    print(f"{name} score : {num1} , {num2}")
    listt.append(num1)
    listt.append(num2)
    return listt 



def Dice():

    print(Fore.CYAN +  "welcome to daizzz")
    print("-" * 100)
    print('\n')
    
    while True:
        print("\npress enter to roll the daizzz (q to quite)")
        key = readchar.readkey()
        if key == readchar.key.ENTER:
            you = []
            computer = []

            appendd(you , "your")
            appendd(computer , "computer")

        elif key == 'q':
            print("\n\n*****************************************************************")
            print(f"your score : {sum(you)}")
            print(f"computers score : {sum(computer)} \n")
            if sum(you) == sum(computer):
                print("draw")
            elif sum(you) > sum(computer):
                print("you won !!!!")
            else:
                print("computer won!!!")
            break


        
        
