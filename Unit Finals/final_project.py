import random


castle = False
treasure_room = False
front_yards = False
crossroads = False
wasteland = False
town = False
cave_entrance = False
blacksmith_house = False
boss_lair = False



sword = False
bandit_knives = False
current_room = "castle"



def proof_action(*args):

	print("What action would you like to take?")

    for x in args:
		print(f"\n{x}")

	while True:
		try:
			action = int(input("Please input the number of your choice here: "))
		except:
			print("That is not a number. Please Try Again!")
		else:
			if action >= 1 and action <= len(args):
				break
			else:
				print("That is not one of the options. Please Try Again!")

	return action





def combat(monster_health, monster_damage, monster_defense, player_health, player_damage, player_defense):

    og_monster_health = monster_health
    monster_defense_buff = 0
	defense_buff = 0

	while True:
		defense_buff = 0
	    action = proof_action("1. attack", "drink a health potion(earn 5-12 health back)", "prepare for opponent attack(add 5 defense for opponent's next turn)")

        if action == 1:
            monster_health -= random.randint(1,8) + player_damage - monster_defense - monster_defense_buff
        elif action == 2:
            player_health += random.randint(5,12)
			if player_health > 30:
				player_health = 30
        elif action == 3:
            defense_buff += 5

        if monster_health <= 0:
            print("You won the battle!!!")
            return True

        monster_action = random.randint(1,3)

		monster_defense_buff = 0

        if monster_action == 1:
            player_health -= random.randint(1,8) + monster_damage - player_defense - defense_buff
        elif monster_action == 2:
            monster_health += random.randint(5,10)
            if monster_health > og_monster_health:
                monster_health = og_monster_health
        elif monster_action == 3:
            monster_defense_buff += 5

        if player_health <= 0:
            return False




def start():
	fighter_type = int(input("""\n\n
				what type of fighter are you?
				1. soldier
				2. rogue
				3. mage
				\n\n"""))

	if fighter_type == 1:
		player_stats ={
			health:30, 
			damage:9, 
			defense:5
		}
	if fighter_type == 2:
			player_stats ={
				health:30, 
				damage:7, 
				defense:6
			}
	if fighter_type == 3:
			player_stats ={
				health:30, 
				damage:10, 
				defense:4
			}

	print("king speech to retrieve his stolen sword")
	return player_stats
	

def castle():
	print("the scene info")
	while True:
		action = proof_action("1. go to the front yards", "2. inspect the room more intently", "3. talk to the king again")

		if action == 1:
			return True, "front yards"
		elif action == 2:
			return True, "treasure room"
		elif action == 3:
			print("extra king speech, blacksmith hint")


def frontYards():
	print("the scene info")
	while True:
		action = proof_action("1. go to the castle", "2. go to the crossroads", "3. inspect the area more intently")

		if action == 1:
			return True, "castle"
		elif action == 2:
			return True, "crossroads"
		elif action == 3:
			print("better description")



def crossroads():
	print("the scene info")

	if crossroads == False:
		if combat(25, 7, 4, player_stats["health"], player_stats["damage"], player_stats["defense"]) == False:
			return True, "game over"
		if bandit_knives == False:
			print("bandit knives description")

	while True:
		action = proof_action("1. go to the front yards", "2. go to the wasteland", "3. go to the town", "4. inspect the area more intently")

		if action == 1:
			return True, "front yards"
		elif action == 2:
			return True, "wasteland"
		elif action == 3:
			return True, "town"
		elif action == 4:
			print("better description")


def wasteland():
	print("the scene info")
	while True:
		action = proof_action("1. go to the cave entrance", "2. go to the crossroads", "3. inspect the area more intently")

		if action == 1:
			return True, "cave entrance"
		elif action == 2:
			return True, "crossroads"
		elif action == 3:
			print("better description")


"""
FUNCTION town
	DISPLAY the scene info
	WHILE true
	action = int(input("What action would you like to take?\n\t1. attack\n\t2. drink a health potion(earn 5-12 health back)\n\t3. prepare for opponent attack(add 5 defense for opponent's next turn)\n"))
	IF they want to go to the cave entrance
		RETURN true for if the player has been in the room, “cave entrance” for the next room

	ELSE IF they want to move to crossroads
		RETURN true for if the player has been in the room, “crossroads” for the next room

	ELSE IF they want to inspect things
		IF they want to inspect the bathroom
			RETURN true for if the player has been in the room, “treasure room” for the next room
		ELSE IF they want to inspect the blacksmith house
			RETURN true for if the player has been in the room, “blacksmith house” for the next room
		ELSE 
			DISPLAY no useful info


FUNCTION caveEntrance
	DISPLAY the scene info
	WHILE true
	action = int(input("What action would you like to take?\n\t1. attack\n\t2. drink a health potion(earn 5-12 health back)\n\t3. prepare for opponent attack(add 5 defense for opponent's next turn)\n"))
	IF they want to go to the boss lair
		RETURN true for if the player has been in the room, “boss lair” for the next room

	ELSE IF they want to move to town
		RETURN true for if the player has been in the room, “town” for the next room
	ELSE IF they want to move to wasteland
		RETURN true for if the player has been in the room, “wasteland” for the next room

	ELSE IF they want to inspect things
		DISPLAY no useful info


FUNCTION bossLair
	DISPLAY the scene info
	IF boss lair key is false
		CALL combat with boss stats
		DISPLAY dropped sword
	WHILE true
	action = int(input("What action would you like to take?\n\t1. attack\n\t2. drink a health potion(earn 5-12 health back)\n\t3. prepare for opponent attack(add 5 defense for opponent's next turn)\n"))
	IF they want to go to the cave entrance
		RETURN true for if the player has been in the room, “cave entrance” for the next room

	ELSE IF they want to move to blacksmith house
		RETURN true for if the player has been in the room, “blacksmith house” for the next room
	ELSE IF they want to pick up sword
		Make sword true
		Add 20 to all player_stats
		DISPLAY sword stats

	ELSE IF they want to inspect things
		DISPLAY no useful info


FUNCTION treasureRoom
	DISPLAY the scene info
	INPUT what stat they want to buff for making it to the treasure room
	WHILE true
	action = int(input("What action would you like to take?\n\t1. attack\n\t2. drink a health potion(earn 5-12 health back)\n\t3. prepare for opponent attack(add 5 defense for opponent's next turn)\n"))
	IF they want to go to the castle
		RETURN true for if the player has been in the room, “castle” for the next room

	ELSE IF they want to move to town
		RETURN true for if the player has been in the room, “town” for the next room
	ELSE IF they want to inspect things
		DISPLAY no useful info


FUNCTION blacksmithHouse
	DISPLAY the scene info
	WHILE true
	action = int(input("What action would you like to take?\n\t1. attack\n\t2. drink a health potion(earn 5-12 health back)\n\t3. prepare for opponent attack(add 5 defense for opponent's next turn)\n"))
	IF they want to go to the boss lair
		RETURN true for if the player has been in the room, “boss lair” for the next room

	ELSE IF they want to move to town
		RETURN true for if the player has been in the room, “town” for the next room
ELSE IF they want to inspect things
		DISPLAY blacksmith backstory


WHILE true

CALL start

WHILE true	
	
	IF current_scene is “castle”
		SET scene castle key, current_scene to CALL castle

	ELSE IF current_scene is “treasure room”
		SET scene castle key, current_scene to CALL treasureRoom

	ELSE IF current_scene is “front yards”
		SET scene castle key, current_scene to CALL frontYards

	ELSE IF current_scene is “crossroads”
		SET scene castle key, current_scene to CALL crossroads

	ELSE IF current_scene is “town”
		SET scene castle key, current_scene to CALL town

	ELSE IF current_scene is “wasteland”
		SET scene castle key, current_scene to CALL wasteland

	ELSE IF current_scene is “cave entrance”
		SET scene castle key, current_scene to CALL caveEntrance

	ELSE IF current_scene is “boss lair”
		SET scene castle key, current_scene to CALL bossLair

	ELSE IF current_scene is “blacksmith house”
		SET scene castle key, current_scene to CALL blacksmithHouse

	ELSE IF current_scene is “game over”
		DISPLAY you died!
		BREAK the loop

INPUT if they want to play again
IF no
	BREAK the loop

"""
