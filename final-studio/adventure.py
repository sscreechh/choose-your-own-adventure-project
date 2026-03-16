import random # importing random for choices
from sys import * # importing sys for exiting the program
import time # importing time to delay text to appear more realistic
import os # importing to make changes to console
from story import * # imports story module
from quitGame import * # imports function to quit the game

os.system('cls' if os.name == 'nt' else 'clear') # clears console on startup

def playGame(): # function that controls the game

    playerHealth = 3
    is_drunk = False
    random_item = ""

    resp = storyIntro()

    if resp == "a":  #Choice: dont go
        IntroA()   

    elif resp == "b": #Go, but not with friends
        playerHealth = IntroB(playerHealth)
        playerHealth, is_drunk = AtParty(playerHealth, False, random_item)
        playerHealth = LeaveNoFriends(playerHealth)

    elif resp == "c": #Go meet with friends
        playerHealth,is_drunk,random_item = IntroC(playerHealth, is_drunk, random_item)
        playerHealth,is_drunk = AtParty(playerHealth, is_drunk,random_item)
        playerHealth = LeaveWFriends(playerHealth)
    
    # next part is partyAftermath, will split off depending on with friends or without friends

if tutorial() == "y":
    playGame()
else:
    os.system('cls' if os.name == 'nt' else 'clear') # clears console
    exit()

