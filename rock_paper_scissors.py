while True:
    try:
        choice1 = str(input("Rock, paper, or scissors? (i.e. rock) "))

        choice2 = str(input("Rock, paper or scissors? "))

        p1wins = False
        
        if choice2 == choice1:
            print("Tie, go again")
        elif choice2 == "Rock" or choice2 == "rock" and choice1 == "Paper" or choice1 == "paper":
            p1wins = True
        elif choice2 == "Rock" or choice2 == "rock" and choice1 == "Scissors" or choice1 == "scissors":
            p1wins = False
        elif choice2 == "Paper" or choice2 == "paper" and choice1 == "Scissors" or choice1 == "scissors":
            p1wins = True
        elif choice2 == "Paper" or choice2 == "paper" and choice1 == "Rock" or choice1 == "rock":
            p1wins = False
        elif choice2 == "Scissors" or choice2 == "scissors" and choice1 == "Rock" or choice1 == "rock":
            p1wins = True
        elif choice2 == "Scissors" or choice2 == "scissors" and chioce1 == "Paper" or choice1 == "paper":
            p1wins = False
            

        if choice1 != "rock" and choice1 != "Rock" and choice1 != "Scissors" and choice1 != "scissors" and choice1 != "Paper" and choice1 != "paper":
            print("Please input a real value")
            break

        if choice2 != "rock" and choice2 != "Rock" and choice2 != "Scissors" and choice2 != "scissors" and choice2 != "Paper" and choice2 != "paper":
            print("Please input a real value")
            break
        
        if p1wins:
            print("Player 1 wins! " + choice1 + " beats " + choice2)
        else:
            print("Player 2 wins! " + choice2 + " beats " + choice1)

        if choice2 == choice1 or p1wins or not p1wins:
            end = str(input("Do you want to end the game? "))
            if end == "Yes" or end == "yes":
                end = True
                end = bool(end)
                break
            else:
                end = False
                end = bool(end)
    except end:
        print("End of game")
                

