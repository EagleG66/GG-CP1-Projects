import random

scenes = {
    castle:False,
    treasure_room:False,
    front_yards:False,
    crossroads:False,
    wasteland:False,
    town:False,
    cave_entrance:False,
    blacksmith_house:False,
    boss_lair:False
}


sword = False
bandit_knives = False
current_room = "castle"


def combat(monster_health, monster_damage, monster_defense):

    og_monster_health = monster_health
    
	while True:
		defense_buff = 0
	    action = int(input("""what action would you like to take?
    1. attack
    2. drink a health potion(earn 5-12 health back)
    3. prepare for opponent attack(add 5 defense for opponent's next turn)"""))

        if action == 1:
            monster_health -= random.randint(1,8) + player_stats["damage"]
        elif action == 2:
            player_stats["health"] += random.randint(5,12)
			if player_stats["health"] > 30:
				player_stats["health"] = 30
        elif action == 3:
            defense_buff = 5

        if monster_health == 0
            print("You won the battle!!!")
            return True

        monster_action = random.randint(1,3)

        if monster_action == 1:
            player_stats["health"] -= random.randint(1,8) + monster_damage
        elif monster_action == 2:
            monster_health += random.randint(5,10)
            if monster_health > og_monster_health:
                monster_health = og_monster_health
        elif monster_action == 3:
            Add 5 to Defense_bufff

        IF player_stats health is 0
            RETURN false for losing




FUNCTION start
	INPUT class_type from player by asking if they want to be a warrior, mage, or rogue

	IF class_type is warrior
		SET player_stats to the following - health: 30, damage: 9, defense: 5
	IF class_type is mage
		SET player_stats to the following - health: 30, damage: 7, defense: 6
	IF class_type is warrior
		SET player_stats to the following - health: 30, damage: 10, defense: 4

	DISPLAY king speech to retrieve his stolen sword
	RETURN player_stats
	

FUNCTION castle
	DISPLAY the scene info
	WHILE true
		INPUT what action they want to take

	IF they want to leave
		RETURN true for if the player has been in the room, “front yards” for the next room
	ELSE IF they want to inspect things
		IF they want to inspect paintings
			RETURN true for if the player has been in the room, “treasure room” for the next 
		ELSE 
			DISPLAY no useful info


FUNCTION frontYards
	DISPLAY the scene info
	WHILE true
	INPUT what action they want to take
	IF they want to go to the castle
		RETURN true for if the player has been in the room, “castle” for the next room

	ELSE IF they want to move to crossroads
		RETURN true for if the player has been in the room, “crossroads” for the next room

	ELSE IF they want to inspect things
		DISPLAY no useful info




FUNCTION crossroads
	DISPLAY the scene info
	IF crossroads key is false
		IF CALL combat with bandit stats is false
			RETURN true for if the player has been in the room, “game over” for losing the battle
		IF bandit_knives is false
			DISPLAY dropped item
	WHILE true
	INPUT what action they want to take
	IF they want to pick up the item
		Add 5 to player_stats damage
		DISPLAY knife stats
	ELSE IF they want to go to front yards
		RETURN true for if the player has been in the room, “front yards” for the next room

	ELSE IF they want to go to town
		RETURN true for if the player has been in the room, “town” for the next room
	ELSE IF they want to go the wasteland
		RETURN true for if the player has been in the room, “wasteland” for the next room
	ELSE IF they want to inspect things
		DISPLAY no useful info


FUNCTION wasteland
	DISPLAY the scene info
	WHILE true
	INPUT what action they want to take
	IF they want to go to the cave entrance
		RETURN true for if the player has been in the room, “cave entrance” for the next room

	ELSE IF they want to move to crossroads
		RETURN true for if the player has been in the room, “crossroads” for the next room

	ELSE IF they want to inspect things
		DISPLAY no useful info


FUNCTION town
	DISPLAY the scene info
	WHILE true
	INPUT what action they want to take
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
	INPUT what action they want to take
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
	INPUT what action they want to take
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
	INPUT what action they want to take
	IF they want to go to the castle
		RETURN true for if the player has been in the room, “castle” for the next room

	ELSE IF they want to move to town
		RETURN true for if the player has been in the room, “town” for the next room
	ELSE IF they want to inspect things
		DISPLAY no useful info


FUNCTION blacksmithHouse
	DISPLAY the scene info
	WHILE true
	INPUT what action they want to take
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
