#PlayPig.py


"""This program is the game of pig. 
A player rolls 2 dice and adds theri total.
You keep rolling until you get a total over 100
Except if you roll a total of 2 (1 and 1) game over. 
You lose if you roll 2 before reaching 100. 
You win if you reach 100."""

import random

def roll_2_dice():
    die1 = random.randrange(1, 7)
    die2 = random.randrange(1, 7)
    print(f"You rolled a {die1} and a {die2} for a total of {die1 + die2}")
    return die1 + die2





#main program

print("Let's play pig!!")


total = 0

while total < 100:
    dice_total = roll_2_dice()
    print(f"Your total is {dice_total}")
    
    if dice_total == die2:
        break
    
    
    
    
    
if total >= 100:
        