# 1. Have computer make choice (x)
# 2. Have user make choice (x)
# 2. a. Verify user input (x)
# 3. Compare choices and determine the winner
#
# 0 -> rock, 1 -> paper, 2 -> scissors

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# HELPER FUNCTIONS AND IMPORTS
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
import random




# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION DEFINITION
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def main():
    gameOn = True

    while gameOn:
        print("")
        compChoice = random.randint(0, 2)

        validChoice = False
        while not validChoice:
            playerChoice = input("Pick a move (rock/paper/scissors): ").lower()
            if playerChoice in ["rock", "r", "paper", "p", "scissors", "s", "quit", "q", "exit", "e"]:
                validChoice = True
            else:
                print("Invalid choice - please try again!")


        if playerChoice == "rock" or playerChoice == "r":

            if compChoice == 0:
                print("You both chose rock - you tie!")
            elif compChoice == 1:
                print("The computer chose paper - you lose!")
            else:
                print("The computer chose scissors - you win!")
            
        elif playerChoice == "paper" or playerChoice == "p":

            if compChoice == 0:
                print("The computer chose rock - you win!")
            elif compChoice == 1:
                print("You both chose paper - you tie!")
            else:
                print("The computer chose scissors - you lose!")

        elif playerChoice == "scissors" or playerChoice == "s":

            if compChoice == 0:
                print("The computer chose rock - you lose!")
            elif compChoice == 1:
                print("The computer chose paper - you win!")
            else:
                print("You both chose scissors - you tie!")

        else:
            gameOn = False
            print("")
            print("Thanks for playing!")

            # --> rock, Rock, ROCK, rOcK -> "rock"


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION CALL
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
main()
