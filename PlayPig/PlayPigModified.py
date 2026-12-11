#PlayPigModified.py



"""This program is the game of pig. Multiple players can compete in modified game
a player rolls 2 dice and adds their total.
You keep rolling until you get a total over 100
Except if you roll a total of 2 (1 and 1), game over.
You lose if you roll 2 before reaching 100.
You win if you reach 100."""

import random

def roll_dice():
    die1 = random.randrange(1, 7)
    die2 = random.randrange(1, 7)
    print(f"You rolled a {die1} and a {die2}", end="")
    
    if die1 == 6 and die2 == 6:
        print(f"Double sixes ! Points earned: 24 ")
        return 24
    
    elif die1 == 1 and die2 == 1:
        print("You lose!")
        return 0
    
    else:
        points = die1 + die2
        print(f" Points earned: {points}")
        return points

def play_pig():
    point_list = []
    total = 0
    turn = input("Press ENTER to roll or type STOP:")
    while turn.upper() != "STOP":
        if turn.upper() == "STOP":
            print("You are disqualified :(")
            break
        dice_total = roll_dice()
        if dice_total == 0:
            break
        total += dice_total
        point_list += [dice_total]
        print(f"Your total is {total}")
        
        if total >= 100:
            print("\n You reached 100!")
            break
        turn = input("Press ENTER to roll or type STOP:")

    if total >= 100:
        return point_list
    elif turn.upper() == "STOP":
        return []
    else:
        return []
#main program

print("Welcome to play pig!")

players = []

number_players = int(input("How many players?"))

while number_players < 2:
    print("You need atleast 2 players.")
    number_players = int(input("How many players?"))

counter = 0

while counter < number_players:
    name = input(f"Enter player {counter+1} name:")
    players += [name]
    counter += 1

total = 0
counter2 = 0
player_outcome = []
while counter2 < number_players: 
    print(f"{players[counter2]}, it's your turn!")
    player_outcome += [play_pig()]
    counter2 += 1

#Results

print("\nRESULTS:")
for i in range(len(players)):
    name = players[i]
    res = player_outcome[i]
    if res == []:
        print(f"{name.upper()}: Did not win.")
    else:
        print(f"{name.upper()}: {res}")
        
        
winning_players = []
min_rolls = 0
for i in range(len(players)):
    if player_outcome[i] == []:
        player_outcome[i] = [1,24,78,7,6,4,3,2,5,7,8,4,2,67,3,1,3,6,7,8,0,4,6,8,6,2,8,65,8,9,0,2,5,7,5,4]
        
        
winner_list = []
for i in range(len(players)):    
    winner_list += [len(player_outcome[i])]
min_rolls = min(winner_list)
winner_number = winner_list.index(min_rolls)
    

print(f"The winner is {players[winner_number]} in {min_rolls} rolls!")