import time

flashlight="false"
key="false"

print("===The fifth night at Freddy's===")
name = input("name? ")
job = "Night Guard"
print("welcome, " + name + " the " + job + "!")
strength = int(input("strength (1-10)? "))
health = 50 + strength * 5
intellegence = 10 - strength
print("Health:", health)
print("Intellegence:", intellegence)
power = 400
party = int(input("how many in your party? (up to 4) "))
each = power // party
spare = power % party
print("power each:", each)
print("Spare power:", spare)
print("-" * 21)
print(name + " the " + job)
print("health: " +str(health))
print("Intellegence: " + str(intellegence))
print("power: " + str(each))
print("-" * 21)

if job == "animatronic".lower():
    room = stageanimatronic
elif job == "Endo":
    room = backstageendo
elif job == "Night Guard":
    room = "partyguard"

if room == "partyguard":
    print("You find yourself outside the pizzaria")
    print("You take a deep breath and slowly open the door")
    print("They know you are there, you know they are watching")
    print("If you want to head to the office, input 1. If you wish to head to the supply closet, press 2.")

    answer = input("1-2: ")

    if answer=="1":
        room="officeguard"
    elif answer=="2":
        room="supply closetguard"
    else:
        print("invalid input")

if room == "officeguard":
    print("You made it to the office but you have no power")
    print("You could either hide or run to the supply closet")
    print("If you wish to hide press 1, if you wish to go to the supply closet press 2")

    rpppppppp = input("1-2: ")

    if rpppppppp == "1":
        room="officehideguard"
    elif rpppppppp == "2":
        room="supply closetguard"

if room == "officehideguard":
    print("You look for a place to hide in the offfice")
    print("However after you search there is no hiding spots")
    print("Then you hear it")
    print("The same slow song he always plays")
    print("As he walks into the office")
    time.sleep(3)
    room = "died"

if room == "died":
    print("You are dead")
    print("You will have to restart")
    time.sleep(3)

if room == "supply closetguard":
    print("You sneak towards the supply closet")
    print("Behind you there is heavy footsteps")
    print("You got out just in time")
    print("you pick up a flashlight and look around")
    flashlight="true"
    print("It seems Freddy has moved on")
    print("Do you run to the pirates cove (1) or hide (2)")
    alpi = input("1 or 2? ")
    if alpi == "1":
        room = "pirateguard"
    elif alpi == "2":
        room = "supplyguardhide"

if room == "supplyguardhide":
    print("You hide under the table just as Freddy walks in")
    print("He didnt spot you, it seems, so he leaves towards the office again")
    print("under the table, you find a key")
    print("The key is blocked, do you, check the desks (1), or the box (2)")
    jame = input("1 or 2? ")
    if jame == "1":
        print("You check the desks frantically")
        print("You found nothing")
        print("You hear fast running and foxy must have heard")
        room == "died"
    elif jame == "2":
        print("You open the box, there is a key")
        print("you run into the party rooms")
        print("you frantically unlock the door and run out")
        room = "lived"

if room == "lived":
    print("Congrats you win, gg")
    
if room == "pirateguard":
    print("You run to pirates cove")
    print("As you frantically traverse the cove you are spotted")
    print("Unfortuntely, you cannot run from foxy")
    room = "died"
