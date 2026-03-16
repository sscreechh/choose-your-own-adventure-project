import sys

def quitGame(resp): # function for quitting game during input responses
    if resp == "quit".lower() or resp == "q".lower():
        sys.exit()