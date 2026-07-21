# 1. Have computer make choice (x)
# 2. Have user make choice
# 2. a. Verify user input
# 3. Compare choices and determine the winner
#
# 1 -> rock, 2 -> paper, 3 -> scissors

import random

compChoice = random.randint(1, 3)
playerChoice = input("Pick a move: ")

print(compChoice)
print(playerChoice)