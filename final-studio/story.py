import time
from quitGame import *
import random 
from turtle import *
import turtle

## GO TO "README.md" for more information

def tutorial(): # function that shows a tutorial
    print("\nThe Curse on Campus Lane") # title
    time.sleep(2)
    print("\nA story by: Elijah Walker & Hunter Rupert-Bass")
    time.sleep(3)
    print("\nTutorial: '1: or 2:' = type 1 or 2") # mini tutorial for typing in responses to input
    print("\nNo numbers = type 'left, right' or 'a, b , c' or 'y, n'")
    print("Type 'quit' at any time to quit the game")
    print("\n")
    time.sleep(3)
    ready = input("Ready? (y/n): ") # response asking if user is ready
    quitGame(ready)
    return ready

def storyIntro(): # function for story's introduction
    print("\nThe day is October 31st, Halloween. It's nighttime and you just awoke up from a deep sleep.")
    time.sleep(3)
    print("\nThe streets of your school, Shire University, alighting with fall spirit.")
    time.sleep(4)
    print("\n*vibration*")
    time.sleep(2)
    print("\nYou look at your phone and see its a text from your group chat.")
    time.sleep(2)
    print("\n\tMark: yoo are you still coming to the party??\n")
    time.sleep(2)
    print("\n\tJamie: They're probably still asleep smh\n")
    time.sleep(1)
    print("\n\tLisa: (laugh emojis)")
    time.sleep(2)
    print("\n\nYou look up finally look at the time to see it's 9pm. From the looks of it, you slept for almost 10 hours.") 
    time.sleep(3)
    global resp
    resp = input("\nWhat will you respond with?:\n\tA: totally forgot. nah im staying home.\n\tB: yeah yeah ill meet yall there\n\tC: yeah lets meet up before we go there\nChoice: ").lower()
    quitGame(resp)
    return resp

def IntroA():  #function for choosing choice A in StoryIntro, you decide not to go
    print("\nYou decided to stay home and not go.")
    time.sleep(2)
    print("\nNever having to experience the awful horrors your friends did. On that fated Halloween night...")
    time.sleep(3)
    print("\nBAD ENDING")
    time.sleep(2)
    exit()


def IntroB(playerHealth):  # function for choosing choice B, you don't meet with friends

    print("\nYou decide you'll head to the Halloween party tonight, but it'll be easier to meet them there.")
    time.sleep(3)
    print("\nYou respond in the groupchat, 'yeah yeah ill meet yall there', and start getting your costume on.")
    time.sleep(2)
    print("\nAs you're heading out your dorm building, you're greeted by the sound of drunk voices and groups everywhere.")
    time.sleep(3)
    print("\nThe sidewalks and streets are far too crowded tonight, you think.")
    time.sleep(2)
    print("\nSo the quickest way to your destination is a shortcut through the campus Woods.")
    time.sleep(3)
    print("\n*crunch crunch*")
    time.sleep(2)
    print("\nThe ground is covered with leaves and sticks as you carefully make your way through")
    time.sleep(2)
    print("\nUntil you notice something you're never seen in the woods before..or even heard about.")
    time.sleep(3)
    print("\n\t* New Map Location Unlocked!: Strange Cabin *")
    time.sleep(3)
    print("\nBefore you can cautiously start walking towards it, you hear a rustling footstep behind you!")
    time.sleep(2)
    
    while True:
        story1 = input("\nWhat will you do?:\n\t1: Run to Party\n\t2: Continue walking to Party\nChoice: ")
        quitGame(story1)

        if story1 == "1":
            print("\nUnfortunately, as you go to run away, you trip and hurt your leg!")
            time.sleep(2)
            playerHealth -= 1
            print("\n*You lose 1 out of 3 Hearts!*\nPlayer Health:",playerHealth, "\nOnly to realize it was only a squirrel behind you..")
            time.sleep(3)
            print("\nWith an injured leg and the strange feeling of being watched...")
            time.sleep(2)
            print("\nYou continue on your path to the party.")
            time.sleep(2)
            break

        elif story1 == "2":
            print("\nYou stand completely still for a moment, waiting")
            time.sleep(3)
            print("\nOnly to see a fat campus squirrel scurry by your feet!")
            time.sleep(2)
            print("\nSighing in relief, you carefully step over more tree roots")
            time.sleep(2)
            print("\nAnd continue your path to the party")
            time.sleep(2)
            break
        else:
            print("Thats not a valid response, try again")
            continue
        break
    return playerHealth


def IntroC(playerHealth, is_drunk, random_item):  # function for choosing choice C, you meet with your friends
    print("\nYou decide the safest option is to meet up before you go, who would want to walk at night alone?")
    time.sleep(3)
    print("\nYou respond in the groupchat, 'yeah lets meet up before we go there'")
    time.sleep(1)
    print("\n\tJamie: since we’re in the same building lets meet at mine")
    time.sleep(2)
    print("\nYou put your phone away and quickly get dressed in your Halloween costume. Finally ready to go, you meet with everyone at Jamie's")
    time.sleep(4)
    print("\n *You arrive in Jamie's dorm*")
    time.sleep(2)
    print("\n\tLisa: Hey someone finally made it!")
    time.sleep(3)
    print("\n\tMark: I'm glad you didn't sleep in. Want anything to drink before we head out?") #Asking the user for a choice that will affect them later
    time.sleep(2)
    
    while True:
        story2 = input("\nChoice: yes or no?: ").lower() #creating an input for the user to respond
        quitGame(story2)

        if story2 == "yes": #checking if user chose yes or else
            print("\n\tMark: Alright, let's get you a drink then!")
            time.sleep(2)
            is_drunk = True  # sets users "drunk" state to True for later
            break
        elif story2 == "no":
            print("\n\tMark: Alright, let's go then.")
            time.sleep(2)
            is_drunk = False
            break
        else:
            print("Thats not a valid response, try again")
            continue
        

    items = ["pepper spray", "flashlight"] # a list for items the user can get now
    random_item = random.choice(items) #randomly choosing between them
    print("\n\tLisa: Before we head out, yall should take this", random_item, "just to be safe out here!") 
    time.sleep(3)
    #playerItems = random_item #ensures random_item will be apart of users item list
    print("\nYou now have",random_item,"!")
    print("\n\tLisa: It is Halloween night after all..")
    time.sleep(2)
    print("\n The group looks at her quizzedly but shrug and take the items.")
    time.sleep(2)
    print("\n\tJamie: Ok now we actually have to go it's almost 11!")
    time.sleep(2)
    return playerHealth, is_drunk, random_item


# THESE FUNCTIONS OPERATE WITHIN NEXT FUNCTIONS SO I PUT THEM FIRST
def killer_attack(playerHealth, random_item):  # function for if the user is being attacked by the killer

    print("\nThe masked figure rushes toward you with unnatural speed!")
    time.sleep(2)
    
    while True:
        choice1 = input("\nChoose your move:\n\tLeft \n\tRight\nChoice: ").lower()
        quitGame(choice1)

        if choice1 == "left": # The user get's attacked twice, here is the first one
            if random_item != "": # whether you have your item protect you from first attack
                print("\nYou used your", random_item, "to block the attack but lost it!")
                time.sleep(3)
            else:
                print("\nYou were attacked! I hope you can dodge the next one!")
                playerHealth -= 1
                time.sleep(2)
                break
    
        elif choice1 == "right":
            if random_item != "": # the item protects the user but they can't use it again
                print("\nYou used your", random_item, "to block the attack but lost it!")
                time.sleep(3)
            else:
                print("\nThe attack missed you! I hope you can dodge the next one!")
                time.sleep(2)
                break
        else:
            print("Thats not a valid response, try again")
            continue
        break

    # Second attack, playerItems do not matter here
    
    while True:
        choice2 = input("\nChoose your move:\n\tLeft \n\tRight\n Choice: ").lower()
        quitGame(choice2)

        if choice2 == "left":
            print("\nThe attack missed you! You might get out of this alive!")
            time.sleep(3)
            break
            
        elif choice2 == "right": 
            print("\nYou were attacked! Were you able to survive the hits?")
            playerHealth -= 1
            time.sleep(3)
            break
        else:
            print("Thats not a valid response, try again")
            continue
    
    print("You have", playerHealth, "health points remaining.") # prints how the remaining hearts the user has left
    time.sleep(4)

    if playerHealth <= 0: # if the user loses all their hearts, either before or after both attacks
        game_over()
        time.sleep(2)
        exit()
    return playerHealth


def game_over(): # a general "game over" screen for any deaths
    print("\nUnfortuntely you were not able to survive the night and lost all hearts!")
    time.sleep(3)
    print("\nThe last thing you see is this looming figure over you..")
    time.sleep(2)
    print("\nPerhaps you will do better next time, player!")
    time.sleep(2)
    screen = turtle.Screen()
    screen.bgcolor("#1d252d")
    turtle.bgpic("wipimage.gif")
    turtle.done()
    # exit()






## function for users arriving at party, and matching functions depending on prior user choices

def AtParty(playerHealth, is_drunk, random_item): # User arrives at party, from here it decides based on the users prior choice

    if resp == "b":  #Didn't meet friends
        playerHealth,is_drunk = withoutfriends(playerHealth,random_item)
    elif resp == "c":  # Met friends
        playerHealth,is_drunk = withfriends(playerHealth, is_drunk, random_item)
    return playerHealth, is_drunk


def withfriends(playerHealth, is_drunk, random_item): # function for meeting with friends and being at the party
    if is_drunk == False: # if the user didn't chose to drink, slightly different dialogue but same story
        print("\nYou finally arrive at the party with your friends, hearing the loud music from the house.") # user can see danger, alert in print statement, then create upstairs/ downstairs option
        time.sleep(3)
        print("\nAs you all wait to get it, you see a strange masked person lingering around outside..")
        time.sleep(3)
        print("\nBrushing it off, you're group finally walks inside and decides what to do next")
        time.sleep(2)
        print("\n\tMark: I'm going to see if they got any drinks first downstairs.")
        time.sleep(2)
        print("\n\tJamie: Imma come with but let's head over to the music.")
        time.sleep(2)
        print("\n\tLisa: Wait I need to head to the bathroom first I think it's upstairs, I'll be quick!")
        time.sleep(3)
        while True:
            story3 = input("\nThe group will need to split up for a bit, will you go:\n\t1: Downstairs\n\t2: Upstairs\nChoice: ") # choice for user to go upstairs or downstairs
            quitGame(story3)
            time.sleep(3)
            if story3 == "1": # go downstairs w/ friends (not drunk)
                print("\nYou decide to continue downstairs, waving Lisa goodbye and following Mark and Jamie.")
                time.sleep(2)
                print("\n\tMark: Watch them run out of drinks by now smh.")
                time.sleep(2)
                print("\n\tJamie: Atleast the DJ is actually good!")
                time.sleep(2)
                print("\nBut before you could respond")
                time.sleep(2)
                print("\nAll the lights in the house shut off!")
                time.sleep(2)
                print("\nIT'S A *BLACKOUT*!!, someone screams nearby")
                time.sleep(3)
                print("\nThe entire room quickly lights up with phone flashlights as people rush to the front door")
                time.sleep(3)
                print("\n\tMark: Whats wrong with having a party in the dark? *laughs*")
                time.sleep(2)
                print("\n\tJamie: *laughs* I guess but the music is gonna be off so we should leave")
                time.sleep(3)
                print("\nAs you all follow the crowd to the door, texting Lisa what's happening, you hear..")
                time.sleep(3)
                print("\n*squelch*")
                time.sleep(2)
                print("\n *loud THUMP*")
                time.sleep(2)
                print("\n * S C R E A M S *")
                time.sleep(2)
                print("\n That's when you finally look ahead and see the masked figure from earlier at the door!")
                time.sleep(3)
                print("\nHolding a bloodied machete!")
                time.sleep(3)
                print("\nAnd sadly it notices you too, and charges toward you!")
                time.sleep(2)
                killer_attack(playerHealth, random_item) # function for anytime the killer attacks you, code near bottom
                print("\nYou swifly dodge out of the killer's reach, running to the front door.")
                time.sleep(2)
                print("\nYour friends rush in front of you, grabbing your arm and getting you all out of there!")
                time.sleep(2)
                print("\nThankfully, Lisa isn't too far behind, having jumped out the window upstairs!")
                time.sleep(3)
                print("\nYour group has survived the terrifying encounter and runs to the dorms.")
                time.sleep(2)
                break

            elif story3 == "2": # go upstairs w/ friends (not drunk)
                print("\nYou decide to head upstairs, waving Mark and Jamie goodbye and following Lisa.")
                time.sleep(3)
                print("\n\tLisa: Thanks for coming with! You can just wait outside I won't take long.")
                time.sleep(2)
                print("\nAs Lisa goes in you open up your phone to check the time")
                time.sleep(2)
                print("\n..Until your phone light is the only thing you can see!")
                time.sleep(2)
                print("\nTHERE'S A *BLACK OUT*!\nYou hear someone scream downstairs.")
                time.sleep(3)
                print("\nWorried for your friends you move to go down the stairs, only to hear a loud *squelch*")
                time.sleep(3)
                print("\nAnd the sound of a body hitting the floor")
                time.sleep(4)
                print("\nThe entire house awakens with blood-curling screams of party-goers, and you need to decide your next move")
                time.sleep(3)
                print("\nYou bang on the bathroom door, alerting Lisa that something horribly wrong is happening")
                time.sleep(3)
                print("\nShe quickly jumps out, looks around, and grabs your hand before running to an empty bedroom.")
                time.sleep(3)
                print("\nShutting the door she asks you, 'What are we gonna do now?!'")
                time.sleep(2)
                
                
                while True:
                    story4 = input("\nYou glance at your two options near you:\n\t1: Stay and Hide\n\t2: Climb out the window\nChoice: ") # choice for users to hide or jump out window
                    quitGame(story4)
                    time.sleep(3)
                    if story4 == "1": # stay and hide option
                        print("\nDeciding your best option is to stay put, you both squeeze into the closet and shut the door")
                        time.sleep(3)
                        print("\nYou both stay completely still, hearing the noise downstairs quiet down aswell")
                        time.sleep(4)
                        print("\n*creak creak*")
                        time.sleep(4)
                        print("\nOf two feet slowly heading up the stairs and towards you!")
                        time.sleep(2)
                        print("\nSlamming open the door, you finally see the strange masked figure from earlier enter the room!")
                        time.sleep(4)
                        print("\nYou think all hope is lost, but Lisa points to the", random_item, "in your pocket!")
                        time.sleep(2)
                        print("\nNodding at her you grab the", random_item, "and wait")
                        time.sleep(4)
                        print("\nThe figure suddenly rips open the closet door but you successfully use your", random_item, "!!")
                        time.sleep(3)
                        print("\nAs the figure covers the two eyeholes on their mask, you and Lisa rush towards the door!")
                        time.sleep(3)
                        print("\nSprinting down the stairs")
                        time.sleep(3)
                        print("\nUntil you finally reach the front door!")
                        time.sleep(2)
                        print("\nThankfully, Mark & Jamie are waiting outside for you, and you follow them out!")
                        time.sleep(3)
                        print("\n\tLisa: F that we're all running straight back to the dorms!")
                        time.sleep(4)
                        break
                
                    elif story4 == "2": # jump out window option
                        print("\nYou give Lisa the calmest face you can muster and say, 'We need to jump out this window, we can't stay here.'")
                        time.sleep(3)
                        print("\nYou open the window, looking down at the roof and small drop")
                        time.sleep(2)
                        print("\n\tLisa: Um noo?? You can jump if you want to but I'm not breaking my leg!")
                        time.sleep(3)
                        print("\nYou sigh and say, 'I don't think we have any other options, we need to leave!'")
                        time.sleep(3)
                        print("\n\tLisa: If you really want to.. but you're going first to catch me.")
                        time.sleep(2)
                        print("\nYou agree, looking one more time at the ground before going for it!")
                        time.sleep(2)
                        print("\nCarefully deciding where to land, you finally *crash* onto the ground")
                        time.sleep(2)
                        print("\nYou made it out the house safely!")
                        time.sleep(3)
                        print("\nAs you try to catch Lisa next, you both fall to the ground and sprain your ankle!")
                        time.sleep(4)
                        playerHealth -= 1
                        print("\nYou have lost a heart! There are", playerHealth, "health points remaining.")
                        time.sleep(3)
                        print("\nAs you two quickly stand to your feet, you see Mark & Jamie run out the house!")
                        time.sleep(3)
                        print("\n\tLisa: OMG I'm glad you guys made it out, now let's get outta here!!")
                        time.sleep(3)
                        break
                    else:
                        print("Thats not a valid response, try again")
                        continue
                break
            else:
                print("Thats not a valid response, try again")
                continue
        

        
    elif is_drunk == True: # if the user chose to drink, different dialogue but same story
        print("\nYou finally arrive at the party with your friends, hearing the loud music from the house.") # user can see danger, alert in print statement, then create upstairs/ downstairs option
        time.sleep(3) 
        print("\nNoticing nothing strange, your group finally walks inside and decides what to do next")
        time.sleep(2)
        print("\n\tMark: I'm going to see if they got any drinks first downstairs.")
        time.sleep(2)
        print("\n\tJamie: Imma come with but let's head over to the music.")
        time.sleep(2)
        print("\n\tLisa: Wait I need to head to the bathroom first I think it's upstairs, I'll be quick!")
        time.sleep(3)
        
        while True:
            story5 = input("\nThe group will need to split up for a bit, will you go:\n\t1: Downstairs\n\t2: Upstairs\nChoice: ") # choice to go upstairs or downstairs
            quitGame(story5)
            time.sleep(3)
            if story5 == "1": # go downstairs option (drunk)
                print("\nYou decide to continue downstairs, waving Lisa goodbye and following Mark and Jamie.")
                time.sleep(2)
                print("\n\tMark: Watch them run out of drinks by now smh.")
                time.sleep(2)
                print("\n\tJamie: Atleast the DJ is actually good!")
                time.sleep(2)
                print("\nBut before you could respond")
                time.sleep(2)
                print("\nAll the lights in the house shut off!")
                time.sleep(2)
                print("\nIT'S A *BLACKOUT*!!, someone screams nearby")
                time.sleep(3)
                print("\nThe entire room quickly lights up with phone flashlights as people rush to the front door")
                time.sleep(3)
                print("\n\tMark: Whats wrong with having a party in the dark? *laughs*")
                time.sleep(2)
                print("\n\tJamie: *laughs* I guess but the music is gonna be off so we should leave")
                time.sleep(3)
                print("\nAs you all follow the crowd to the door, texting Lisa what's happening, you hear..")
                time.sleep(3)
                print("\n*squelch*")
                time.sleep(2)
                print("\n *loud THUMP*")
                time.sleep(2)
                print("\n * S C R E A M S *")
                time.sleep(2)
                print("\n That's when you finally look ahead and see a masked figure at the front door")
                time.sleep(3)
                print("\nHolding a bloodied machete!")
                time.sleep(2)
                print("\nAnd sadly it notices you too, and charges toward you!")
                time.sleep(3)
                killer_attack(playerHealth, random_item) # function for anytime the killer attacks you, code near bottom
                print("\nYou swifly dodge out of the killer's reach, running to the front door.")
                time.sleep(2)
                print("\nYour friends rush in front of you, grabbing your arm and getting you all out of there!")
                time.sleep(2)
                print("\nThankfully, Lisa isn't too far behind, having jumped out the window upstairs!")
                time.sleep(3)
                print("\nYour group has survived the terrifying encounter and runs to the dorms.")
                time.sleep(2)
                break

            elif story5 == "2": #go upstairs option (drunk)
                print("\nYou decide to head upstairs, waving Mark and Jamie goodbye and following Lisa.")
                time.sleep(3)
                print("\n\tLisa: Thanks for coming with! You can just wait outside I won't take long.")
                time.sleep(2)
                print("\nAs Lisa goes in you open up your phone to check the time")
                time.sleep(2)
                print("\n..Until your phone light is the only thing you can see!")
                time.sleep(2)
                print("\nTHERE'S A *BLACK OUT*!\nYou hear someone scream downstairs.")
                time.sleep(3)
                print("\nWorried for your friends you move to go down the stairs, only to hear a loud *squelch*")
                time.sleep(3)
                print("\nAnd the sound of a body hitting the floor")
                time.sleep(4)
                print("\nThe entire house awakens with blood-curling screams of party-goers, and you need to decide your next move")
                time.sleep(3)
                print("\nYou bang on the bathroom door, alerting Lisa that something horribly wrong is happening")
                time.sleep(3)
                print("\nShe quickly jumps out, looks around, and grabs your hand before running to an empty bedroom.")
                time.sleep(3)
                print("\nShutting the door she asks you, 'What are we gonna do now?!'")
                time.sleep(2)
                
                while True:
                    story6 = input("\nYou glance at your two options near you:\n\t1: Stay and Hide\n\t2: Climb out the window\nChoice: ") # choice to hide or jump out window
                    quitGame(story6)
                    time.sleep(3)
                    if story6 == "1": # stay and hide option
                        print("\nDeciding your best option is to stay put, you both squeeze into the closet and shut the door")
                        time.sleep(3)
                        print("\nYou both stay completely still, hearing the noise downstairs quiet down aswell")
                        time.sleep(4)
                        print("\n*creak creak*")
                        time.sleep(4)
                        print("\nOf two feet slowly heading up the stairs and towards you!")
                        time.sleep(2)
                        print("\nSlamming open the door, you finally see the strange masked figure enter the room")
                        time.sleep(2)
                        print("\nYou think all hope is lost, but Lisa points to the", random_item, "in your pocket!")
                        time.sleep(2)
                        print("\nNodding at her you grab the", random_item, "and wait")
                        time.sleep(4)
                        print("\nThe figure suddenly rips open the closet door but you successfully use your", random_item, "!!")
                        time.sleep(3)
                        print("\nAs the figure covers the two eyeholes on their mask, you and Lisa rush towards the door!")
                        time.sleep(3)
                        print("\nSprinting down the stairs")
                        time.sleep(3)
                        print("\nUntil you finally reach the front door!")
                        time.sleep(2)
                        print("\nThankfully, Mark & Jamie are waiting outside for you, and you follow them out!")
                        time.sleep(3)
                        print("\n\tLisa: F that we're all running straight back to the dorms!")
                        time.sleep(4)
                        break
                    elif story6 == "2": # jump out window option
                        print("\nYou give Lisa the calmest face you can muster and say, 'We need to jump out this window, we can't stay here.'")
                        time.sleep(3)
                        print("\nYou open the window, looking down at the roof and small drop")
                        time.sleep(2)
                        print("\n\tLisa: Um noo?? You can jump if you want to but I'm not breaking my leg!")
                        time.sleep(3)
                        print("\nYou sigh and say, 'I don't think we have any other options, we need to leave!'")
                        time.sleep(3)
                        print("\n\tLisa: If you really want to.. but you're going first to catch me.")
                        time.sleep(2)
                        print("\nYou agree, looking one more time at the ground before going for it!")
                        time.sleep(2)
                        print("\nCarefully deciding where to land, you finally *crash* onto the ground")
                        time.sleep(2)
                        print("\nYou made it out the house safely!")
                        time.sleep(3)
                        print("\nAs you try to catch Lisa next, you both fall to the ground and sprain your ankle!")
                        time.sleep(4)
                        playerHealth -= 1
                        print("\nYou have lost a heart! There are", playerHealth, "health points remaining.")
                        time.sleep(3)
                        print("\nAs you two quickly stand to your feet, you see Mark & Jamie run out the house!")
                        time.sleep(3)
                        print("\n\tLisa: OMG I'm glad you guys made it out, now let's get outta here!!")
                        time.sleep(3)
                    break
                break
            else:
                print("Thats not a valid response, try again")
                continue
            
    return playerHealth, is_drunk

def withoutfriends(playerHealth, random_item): # function for being at the party but without your friends
    if random_item == None:
        random_item = ""
    print("\nYou finally make it to the party alone, and look around for your friends.")
    time.sleep(3)
    print("\nThe sounds of loud music and laugher fill your ears as you peer around for anyone familiar.")
    time.sleep(3)
    print("\nNot immediately seeing them, you decide to just look around more inside.")
    time.sleep(3)
    
    while True:
        story7 = input("\nWhere will you search for them?:\n\t1: Upstairs\n\t2: Downstairs\nChoice: ").lower()
        quitGame(story7)
        if story7 == "1":  # option to go upstairs (alone)
            print("\nYou decide to start your search upstairs for your friends.")
            time.sleep(3)
            print("\nBut first you needed to use the restroom, after having to wait in line.")
            time.sleep(3)
            print("\nAs you stand near the door waiting, you open up your phone to text your friends.")
            time.sleep(2)
            print("\n..Until your phone light is the only thing you can see!")
            time.sleep(2)
            print("\nTHERE'S A *BLACK OUT*!\nYou hear someone scream downstairs.")
            time.sleep(3)
            print("\nWorried for your friends you move to go down the stairs, only to hear a loud *squelch*")
            time.sleep(4)
            print("\nAnd the sound of a body hitting the floor")
            time.sleep(4)
            print("\nAll of downstairs awakens with blood-curling screams of party-goers, and you need to decide your next move.")
            time.sleep(4)
            print("\nYou quickly run into a nearby bedroom, knowing something horribly wrong is happening.")
            time.sleep(3)
            print("\nNow completely alone upstairs, you text your friends to alert them to leave ASAP.")
            time.sleep(3)
            print("\nBut how will you get out of this alive?")
            time.sleep(2)
            

            while True:
                story8 = input("\nYou glance at the only two options near you:\n\t1: Stay and Hide\n\t2: Climb out the window\nChoice: ") # choice for users to hide or jump out window
                quitGame(story8)
                time.sleep(3)
                if story8 == "1": # stay and hide option
                    print("\nDeciding your best option is to stay put, you squeeze into the closet and shut the door.")
                    time.sleep(3)
                    print("\nYou stay hidden completely still, hearing the noise downstairs quiet down aswell")
                    time.sleep(4)
                    print("\n*creak creak*")
                    time.sleep(4)
                    print("\nOf two feet slowly heading up the stairs and towards you!")
                    time.sleep(2)
                    print("\nSlamming open the door, you finally see a strange masked figure enter the room!")
                    time.sleep(2)
                    print("\nYou think all hope is lost, as you have no items to protect yourself...")
                    time.sleep(3)
                    print("\nSuddenly, the masked figure rips open the closet door, and reaches to attack you!")
                    time.sleep(3)
                    killer_attack(playerHealth, random_item) # function for whenever the killer attacks user
                    print("\nThankfully you were able to evade all the killer's attacks!")
                    time.sleep(3)
                    print("\nAs the figure tries to regain their balance, you rush towards the door!")
                    time.sleep(3)
                    print("\nSprinting down the stairs")
                    time.sleep(3)
                    print("\nUntil you finally reach the front door!")
                    time.sleep(2)
                    print("\nYou continue running until you're out of the neighborhood.")
                    time.sleep(3)
                    print("\n\tTo Groupchat: Ok SERIOUSLY WHERE TF ARE YOU GUYS???")
                    time.sleep(4)
                    break
                elif story8 == "2": # jump out window option
                    print("\nYou decide there's only 1 quick way to get out of this, you gotta jump through the window!")
                    time.sleep(4)
                    print("\nYou open the window, looking down at the roof and small drop below.")
                    time.sleep(3)
                    print("\nYou might get hurt, but you don't have many options, you need to leave!")
                    time.sleep(4)
                    print("\nCarefully deciding where to land, you finally *crash* onto the ground!")
                    time.sleep(2)
                    print("\nYou made it out the house safely!")
                    time.sleep(3)
                    print("\nUntil you feel the sharp pain of your brand new sprained ankle!")
                    time.sleep(4)
                    playerHealth -= 1
                    print("\nYou have lost a heart! There are", playerHealth, "health points remaining.")
                    time.sleep(4)
                    print("\nAtleast you made it out the house alive, now you need to get far away!")
                    time.sleep(3)
                    print("\n\tTo Groupchat: Ok SERIOUSLY WHERE TF ARE YOU GUYS???")
                    time.sleep(4)
                    break
                else:
                    print("Thats not a valid response, try again")
                    continue


        elif story7 == "2": # option to go downstairs (alone)
            print("\nYou decide to continue downstairs, figuring it's most likely they're here with everyone else.")
            time.sleep(4)
            print("\nThe party is active and the crowd is almost wall to wall as you move through.")
            time.sleep(3)
            print("\n\t'Ill text the group and see if they're getting drinks', you think to yourself")
            time.sleep(3)
            print("\nBut before you could reach your phone..")
            time.sleep(2)
            print("\nAll the lights in the house shut off!")
            time.sleep(2)
            print("\nIT'S A *BLACKOUT*!!, someone screams nearby")
            time.sleep(3)
            print("\nThe entire room quickly lights up with phone flashlights as people rush to the front door")
            time.sleep(3)
            print("\nAs you follow the crowd to the door, texting the group what's happening, you hear..")
            time.sleep(4)
            print("\n*squelch*")
            time.sleep(3)
            print("\n *loud THUMP*")
            time.sleep(3)
            print("\n * S C R E A M S *")
            time.sleep(3)
            print("\n That's when you finally look ahead and see a masked figure at the front door!")
            time.sleep(3)
            print("\nHolding a bloodied machete!")
            time.sleep(2)
            print("\nAnd sadly it notices you too, and charges toward you!")
            time.sleep(3)
            killer_attack(playerHealth, random_item) # function for anytime the killer attacks you, code near bottom
            print("\nYou swifly dodge out of the killer's reach, running to the front door!")
            time.sleep(2)
            print("\nFinally reaching outside you run like you never have before to safety!")
            time.sleep(3)
            print("\nAtleast you made it out the house alive, now you need to get far away!")
            time.sleep(3)
            print("\n\tTo Groupchat: Ok SERIOUSLY WHERE TF ARE YOU GUYS???")
            time.sleep(4)
            break
        else:
            print("Thats not a valid response, try again")
            continue
        break
    return playerHealth, False


def partyAftermath(playerHealth): # FINAL FUNCTIONS FOR ENDING OF THE GAME (with or without friends)
    if resp == "b": # without friends
        playerHealth = LeaveNoFriends(playerHealth)
    if resp == "c": #with friends
        playerHealth = LeaveWFriends(playerHealth)
    return playerHealth



def FinalAct(playerHealth): # Final ending function for most choices, placed before other functions so that it can be called
    print("\nIt seems like all hope it lost until you're finally able to see the glow of the dorms!")
    time.sleep(3)
    print("\n\tJamie: Hurry into the building!")
    time.sleep(2)
    print("\n\tLisa: Forget the elevator, it's quicker up the stairs!")
    time.sleep(2)
    print("\nThe group rushes through the entrance up the stairs, hoping the killer won't be able to follow inside.")
    time.sleep(3)
    print("\nYou all make it back to Jamie's room frantically discussing what you all just witnessed!")
    time.sleep(4)
    print("\nAs you all recall what happened in the house, you see Jamie staring out his window..")
    time.sleep(3)
    print("\n\tLisa: Jamie what are you doing over there? We need to call the cops!")
    time.sleep(3)
    print("\nHe continues standing motionless")
    time.sleep(3)
    print("\nThe group stands and joins him at the window")
    time.sleep(2)
    print("\nOnly to see the figure, under a light down below")
    time.sleep(3)
    print("\nStaring right back at them!")
    time.sleep(3)
    print("\nThe college students did their best to survive up to this point, no matter the obstables thrown at them.")
    time.sleep(4)
    print("\nBut perhaps..there was more that needed to be done.. deep in the campus woods")
    time.sleep(3)
    print("\nTo release them of this Campus Curse!")
    time.sleep(3)
    print("\nYou've reached Story Ending 1 of 3!")
    time.sleep(3)
    print("\nYou survived with", playerHealth, "health points remaining!")
    time.sleep(3)
    print("\n'Are We Really Safe?' ending completed!")




def LeaveWFriends(playerHealth): # function for being with friends after the party
    print("\nYou and your friends are all able to run away from the party!")
    time.sleep(3)
    print("\nAnd since you have them, the killer doesn't immediately chase after you!")
    time.sleep(3)
    print("\n\tMark: What the hell are we gonna do now?? That man could be anywhere!")
    time.sleep(3)
    print("\n\tJamie: Atleast we have each other.. and it's busy tonight so the police should be around.")
    time.sleep(3)
    print("\n\tLisa: We don't have time to wait for them, we need somewhere safe to go!")
    time.sleep(3)
    print("\nThe group is in odds about what to do next after such horrifying events and close calls.")
    time.sleep(3)

    while True:
        story10 = str(input("\nWhat should your group do next?:\n\t1: Stop and catch your breath\n\t2: Run back to dorm\nChoice: ")) # gives users 2 choices and an input to respond to
        quitGame(story10)

        if story10 == "1": # choice to stop and catch breath
            print("\nThe entire group was able to catch their breath after running through the neighborhood.")
            time.sleep(3)
            print("\nThankfully, since you were able to do so, no one got left behind!")
            time.sleep(3)
            print("\nAfter standing for a second, your group continues their run to the dorms.")
            time.sleep(3)
            FinalAct(playerHealth) # this sends the user to 1 of the main endings
            break
           

        elif story10 == "2": # choice to run back to dorm
            print("\nYou group continues running and running, never stopping for anything!")
            time.sleep(2)
            print("\nThrough the neighborhoods, down the campus streets")
            time.sleep(2)
            print("\nDesperately trying to reach the dorms!")
            time.sleep(2)
            print("\nHowever not everyone in your group has the staminia to keep going,")
            time.sleep(2)
            print("\nAnd as you enter the woods near the dorms, Mark trips and hurts his leg!")
            time.sleep(3)
            print("\nYour first thought is to stop and help Mark up, until you hear a blood-curdling cackle..")
            time.sleep(3)

            while True:
                story11 = input("\nWhat will you do?:\n\t1: Stop and help Mark\n\t2: Keeping running away with the group\nChoice: ")
                quitGame(story11)

                if story11 == "1": # stop and help Mark choice
                    print("\nYou swiftly reach down and pull Mark up, both of you straining with effort.")
                    time.sleep(3)
                    print("\nYou're both fully on your feet when you feel cold metal press against your back..")
                    time.sleep(3)
                    print("\nDo you have enough Hearts to survive this terrible killer?")
                    time.sleep(3)

                    if playerHealth <= 1: # If the user has 1 heart remaining, this choice (saving Mark) will lead to game over
                        game_over()
                    elif playerHealth  >= 2: # If the user has 2 hearts remaining still, they lose 1 but save Mark
                        playerHealth -= 1
                        print("\nYou're able to pull away from the cold metal and blindly *kick* behind you!")
                        time.sleep(3)
                        print("\nYou hear a groan of pain, letting you know it's time for you to run away!")
                        time.sleep(3)
                        print("\nWith Mark leaning onto you and the rest of the group ahead, you're all able to reach the dorms!")
                        time.sleep(3)
                        FinalAct(playerHealth) # this sends the user to 1 of the main endings
                    break
                        
                elif story11 == "2": #keep running away choice
                    print("\nYou take 1 final look back at your friend before sprinting away from them, their shrill scream filling the air")
                    time.sleep(4)
                    print("\n* S C R E A M S *")
                    time.sleep(2)
                    print("\n* s i l e n c e *")
                    time.sleep(2)
                    print("\nYou rush back to meet with the rest of your friends, and finally make it to the dorms.")
                    time.sleep(3)
                    print("\nThe guilt of your decision will stay with you forever.")
                    time.sleep(3)
                    FinalAct(playerHealth) # this sends the user to 1 of the main endings
                    break
                else:
                    print("That is not a valid response, try again.")
                    continue
            break

        else:
            print("That is not a valid response, try again.")
    return playerHealth #ALWAYS ADD AT END


def LeaveNoFriends(playerHealth): # function for being without friends after the party
    print("\nYour message remains unanswered as you continue running out the neighborhood!")
    time.sleep(3)
    print("\nUnfortunately for you, the killer notices you're alone and chases after you!")
    time.sleep(2)
    print("\nYou scream and run for your life, realizing theres only so many places to go")
    time.sleep(3)
    print("\nAnd people see your attacker as a normal Halloween party-goer!")
    time.sleep(3)
    print("\nFinally touching down on campus soil,")
    time.sleep(2)

    while True:
        story12 = input("\nWhere will you decide to go next?:\n\t1: Run back to dorm\n\t2: Run to Secret Area in woods\nChoice: ")
        quitGame(story12)

        if story12 == "1": # run back to dorms
            print("\nIt seems like all hope it lost until you're finally able to see the glow of the dorms!")
            time.sleep(3)
            print("\n\tYou rush to the entrance, quickly scanning your ID and heading to the stairs")
            time.sleep(4)
            print("\nYou silently hope the killer won't be able to follow inside.")
            time.sleep(3)
            print("\nYou safely make it back to your room frantically reaching to call 911.")
            time.sleep(4)
            print("\n\t'I hope my friends made it out safe' you think to yourself")
            time.sleep(3)
            print("\nOnly then hearing a")
            time.sleep(3)
            print("\n\t* knock knock *")
            time.sleep(4)
            print("\nAt your own door!")
            time.sleep(4)
            print("\nYou tried your best to survive up to this point, no matter the obstables thrown at you.")
            time.sleep(4)
            print("\nBut perhaps..there was more that needed to be done.. deep in the campus woods")
            time.sleep(3)
            print("\nTo release you of this Campus Curse!")
            time.sleep(3)
            print("\nYou've reached Story Ending 2 of 3!")
            time.sleep(2)
            print("\nYou survived with", playerHealth, "health points remaining!")
            time.sleep(3)
            print("\n'Are You Really Safe?' ending completed!")
            time.sleep(2)
            game_over()
            exit()

        elif story12 == "2": #run to secret cabin in woods (BEST ENDING)
            print("\nRunning into the woods, you still think about that Strange Cabin you saw earlier")
            time.sleep(3)
            print("\nPerhaps that will be a good place to hide?")
            time.sleep(3)
            print("\nWith no time left to think, you head straight for it, hoping someone is inside")
            time.sleep(3)
            print("\nOnly when you go to knock, the door is already unlocked!")
            time.sleep(3)
            print("\n\t* You enter the Strange Cabin *")
            time.sleep(2)
            print("\nYou instantly notice the inside is dilapidated and nearly unstable..")
            time.sleep(3)
            print("\nthe wind rustling from outside and through the cabin walls")
            time.sleep(3)
            print("\nYou're surrounded by vine-covered walls, broken furniture, and discarded books wherever they can fit.")
            time.sleep(5)
            print("\nFurther in, a few candles casting the cabin into a haunted light.")
            time.sleep(3)
            print("\nThe candles themselves are uniformly placed around a framed picture of a woman, and tattered clothes.")
            time.sleep(5)
            print("\n\t'What is this place?', you think to yourself")
            time.sleep(2)
            print("\n\t'Just sitting in the middle of a college campus?'")
            time.sleep(3)
            print("\n\t'Why has no one ever noticed this?'")
            time.sleep(3)
            print("\n* WHERE *")
            time.sleep(2)
            print("\n* ARE *")
            time.sleep(2)
            print("\n* YOU..?")
            time.sleep(3)
            print("\nYou’re interrupted by these thoughts from an unearthly voice outside the cabin!")
            time.sleep(3)
            print("\nThere's only so many options left on your own..")
            time.sleep(2)

            while True:
                story13 = input("\nWhat will you do\n\t1: Find somewhere to hide\n\t2: Investigate the Picture\nChoice: ")
                quitGame(story13)

                if story13 == "1": # find somewhere to hide (insta death)
                    print("\nYou look around, only noticing a cobb-webbed filled closet as the only place to hide")
                    time.sleep(3)
                    print("\nJust as you close the door..")
                    time.sleep(2)
                    print("\n* SLAM *")
                    time.sleep(2)
                    print("\n* WOOD BREAKING *")
                    time.sleep(3)
                    print("\nThe killer has made their way in!")
                    time.sleep(3)
                    print("\n\t???: I'm glad you found your way into my home..")
                    time.sleep(4)
                    print("\n\t???: Too bad I know it better than you do, student!")
                    time.sleep(3)
                    print("\nYou don't even have the time to produce a scream before the closet door is slammed open...")
                    time.sleep(2)
                    game_over()
                    break

                elif story13 == "2": # investigate the picture
                    print("\nYou lean over the table with the candles and photo")
                    time.sleep(2)
                    print("\nHoping, praying it can give you any sort of clues out of this nightmare!")
                    time.sleep(3)
                    print("\nThe sudden sound of crunching footsteps from outside startles you more")
                    time.sleep(2)
                    print("\nThe fear leading you not to realize you knocked a candle over!")
                    time.sleep(3)
                    print("\nThe flames reach over the photo and quickly ignite the clothes with it")
                    time.sleep(3)
                    print("\nFinally noticing you step back!")
                    time.sleep(2)
                    print("\nBut the damage had already been done...")
                    time.sleep(2)
                    print("\nEverything ignites into a hellish blue flame!")
                    time.sleep(3)
                    print("\nAnd you hear the sounds of tortured screams coming from within them")
                    time.sleep(3)
                    print("\nAs the blue fire spreads further within the cabin, you slowly shuffled towards the door, watching in awe")
                    time.sleep(4)
                    print("\n\t???: WHAT. HAVE. YOU. DONE?")
                    time.sleep(3)
                    print("\nThe voice outside halts you, but before it can get any closer to the door..")
                    time.sleep(3)
                    print("\n\t???: * BLOOD-CURDLING SCREAM *")   
                    time.sleep(3)
                    print("\n\t* Utter silence *")     
                    time.sleep(2)
                    print("\nYou can no longer hear the voice outside. Only the sound of something heavy falling to the ground")  
                    time.sleep(3)
                    print("\nYou finally rush out of the cabin, the flames behind you")
                    time.sleep(3)
                    print("\nSeeing no killer figure there...only a bloodied machete lying in the leaves..")
                    time.sleep(3)
                    print("\nYou had no idea what your actions unlocked that day,")
                    time.sleep(3)
                    print("\nWhat long-lasting curse you finally released from your poor school.")    
                    time.sleep(3)
                    print("\nBut you can feel the air finally lighten, as a new free age has begun for Shire University!")  
                    time.sleep(5)
                    print("\nYour (accidental) heroic acts have lifted Shire of it's cursed Halloween killer!")
                    time.sleep(4)
                    print("\nYou've reached Story Ending 3 of 3! The best ending for your character!")
                    time.sleep(3)
                    print("\nYou survived with", playerHealth, "health points remaining!")
                    time.sleep(3)
                    print("\n'The Curse is Lifted' ending completed!")
                    time.sleep(3)
                    exit()
                    break
                    
                else:
                    print("That is not a valid response, try again.")
                    continue

        else:
            print("That is not a valid response, try again.")
            continue

        break









