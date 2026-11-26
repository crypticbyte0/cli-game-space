import questionary as que
import random 

computers_score = []
myscore = []

def Rule(myChoice , computers_choice):

    global computers_score 
    global myscore 
    emoji = ["🪨" , "✂️" , "📃"]

    dict = {
         "rock" : emoji[0],
         "paper" : emoji[2],
         "scissor" : emoji[1]
    }

    if myChoice == "r" or myChoice == "rock":
        print(f"you chose ROCK {emoji[0]}")
        print(f"computer chose {computers_choice.upper()} {dict[computers_choice]}")
        if computers_choice ==  "paper":
            computers_score.append(1)
        elif computers_choice == "scissor":
            myscore.append(1)
    elif myChoice == "s" or myChoice == "scissor":
        print(f"you chose SCISSOR {emoji[1]}")
        print(f"computer chose {computers_choice.upper()} {dict[computers_choice]}")
        if computers_choice ==  "rock":
            computers_score.append(1)
        elif computers_choice == "paper":
                myscore.append(1)
    elif myChoice == "paper" or myChoice == "p":
        print(f"you chose PAPER {emoji[2]}")
        print(f"computer chose {computers_choice.upper()} {dict[computers_choice]}")
        if computers_choice ==  "scissor":
                computers_score.append(1)
        elif computers_choice == "rock":
                myscore.append(1)
    elif myChoice == "q":
         pass
    else:
         print(f"{myChoice} is a invalid input")

    return computers_score , myscore 

    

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

    

    while True:
        myChoice = que.text("rock(r)/paper(p)/scissor(s) (q to exit)").ask()
        computers_choice = random.choice(choice)
        myChoice = myChoice.lower()

        winner = None 

        if sum(computers_score) < sum(myscore):
             winner = "computer"
        else:
             winner = "you"

        if myChoice == "q":
            print("exited!!!!")
            print("---------------------------")

            print(f'''
            your score : {sum(computers_score)}
            computers score : {sum(myscore)}  
            {winner} won 
            ''')

            break 

        Rule(myChoice , computers_choice)


