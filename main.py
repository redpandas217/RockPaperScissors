import random
print("Welcome to Rock, Paper, Scissors! Best Out of Three is Crowned the Winenr.")
choices = ['Rock', 'Paper', 'Scissors']
computerdecision = random.choice(choices)
rounds = 0
playerpoints = 0
computerpoints = 0
while rounds < 3:
    playerdecision = input("Choose Your Weapon!")
    if computerdecision.lower() == 'rock' and playerdecision.lower() == 'rock':
        print("(    )")
        print("(    )")
        print("Tie, Try Again!")
        print("Computer Points:" + str(computerpoints) + " Player Points:" + str(playerpoints))
    elif computerdecision.lower() == 'paper' and playerdecision.lower() == 'paper':
        print("[]")
        print("[]")
        print("Tie, Try Again!")
        print("Computer Points:" + str(computerpoints) + " Player Points:" + str(playerpoints))
    elif computerdecision.lower() == 'scissors' and playerdecision.lower() == 'scissors':
        print("&<")
        print(">&")
        print("Tie, Try Again!")
        print("Computer Points:" + str(computerpoints) + " Player Points:" + str(playerpoints))
    elif computerdecision.lower() == 'rock' and playerdecision.lower() == 'paper':
        print("(    )")
        print("[]")
        print("Player Win!")
        rounds = rounds + 1
        playerpoints = playerpoints + 1
        print("Computer Points:" + str(computerpoints) + " Player Points:" + str(playerpoints))
    elif computerdecision.lower() == 'rock' and playerdecision.lower() == 'scissors':
        print("(    )")
        print(">&")
        print("Computer Win!")
        rounds = rounds + 1
        computerpoints = computerpoints + 1
        print("Computer Points:" + str(computerpoints) + " Player Points:" + str(playerpoints))
    elif computerdecision.lower() == 'paper' and playerdecision.lower() == 'rock':
        print("[]")
        print("(    )")
        print("Computer Win!")
        rounds = rounds + 1
        computerpoints = computerpoints + 1
        print("Computer Points:" + str(computerpoints) + " Player Points:" + str(playerpoints))
    elif computerdecision.lower() == 'paper' and playerdecision.lower() == 'scissors':
        print("[]")
        print(">&")
        print("Player Win!")
        rounds = rounds + 1
        playerpoints = playerpoints + 1
        print("Computer Points:" + str(computerpoints) + " Player Points:" + str(playerpoints))
    elif computerdecision.lower() == 'scissors' and playerdecision.lower() == 'rock':
        print("&<")
        print("(    )")
        print("Player Win!")
        rounds = rounds + 1
        playerpoints = playerpoints + 1
        print("Computer Points:" + str(computerpoints) + "Player Points:" + str(playerpoints))
    elif computerdecision.lower() == 'scissors' and playerdecision.lower() == 'paper':
        print("&<")
        print("[]")
        print("Computer Win!")
        rounds = rounds + 1
        computerpoints = computerpoints + 1
        print("Computer Points:" + str(computerpoints) + " Player Points:" + str(playerpoints))
    else:
        print("You are stupid.")
if computerpoints == 3:
    print("You Lose, Wow You Really Suck.")
elif playerpoints == 3:
    print("Rock, Paper, Scissors Champion!!!")
elif computerpoints > playerpoints and computerpoints != 3:
    print("Computer Win!")
elif playerpoints > computerpoints and playerpoints != 3:
    print("Player Win!")

