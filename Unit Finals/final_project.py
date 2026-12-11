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
king_note = False


def proof_action(*args):

    print("\nWhat action would you like to take?")

    for x in args:
        print(f"\n{x}")

    while True:
        try:
            action = int(input("\nPlease input the number of your choice here: "))
        except:
            print("\nThat is not a number. Please Try Again!")
        else:
            if action >= 1 and action <= len(args):
                print("\033[H\033[J", end="")
                break
            else:
                print("\nThat is not one of the options. Please Try Again!")

    return action


def combat(monster_health, monster_damage, monster_defense, player_health, player_damage, player_defense):

	og_monster_health = monster_health
	monster_defense_buff = 0
	defense_buff = 0

	while True:
		defense_buff = 0
		action = proof_action("1. attack", "2. drink a health potion(earn 5-12 health back)", "3. prepare for opponent attack(add 5 defense for opponent's next turn)")

		if action == 1:
			monster_health -= random.randint(1, 8) + player_damage - monster_defense - monster_defense_buff
		elif action == 2:
			player_health += random.randint(5, 12)
			if player_health > 30:
				player_health = 30
		elif action == 3:
			defense_buff += 5

		if monster_health <= 0:
			print("\nYour final strike lands true! Your enemy collapses to the ground. You won the battle!!!\n")
			return True

		print(f"Your health: {player_health}\nMonster Health: {monster_health}")

		monster_action = random.randint(1, 3)

		monster_defense_buff = 0

		if monster_action == 1:
			player_health -= random.randint(1, 8) + monster_damage - player_defense - defense_buff
		elif monster_action == 2:
			monster_health += random.randint(5, 10)
			if monster_health > og_monster_health:
				monster_health = og_monster_health
		elif monster_action == 3:
			monster_defense_buff += 5

		if player_health <= 0:
			return False

		print(f"Your health: {player_health}\nMonster Health: {monster_health}")


def start():

	while True:
		try:
			fighter_type = int(input("""what type of fighter are you?
	1. warrior
	2. rogue
	3. mage
	"""))
		except:
			print("Please Input A Nmuber")
		else:
			if fighter_type >= 1 and fighter_type >= 3:
				break
			else:
				print("That is not one of the options. Please Try Again")

	print("\033[H\033[J", end="")

	if fighter_type == 1:
		player_stats = {
			"health": 30,
			"damage": 9,
			"defense": 5
		}
	if fighter_type == 2:
		player_stats = {
			"health": 30,
			"damage": 7,
			"defense": 6
		}
	if fighter_type == 3:
		player_stats = {
			"health": 30,
			"damage": 10,
			"defense": 4
		}

	print("You kneel before the golden throne as the King paces anxiously across the marble floor. 'A cunning thief has breached our vaults and stolen my ancestral sword!' he declares. 'Its blade holds an ancient, terrible power—if left in the wrong hands, it will doom us all. Track the thief across the realm and return the sword to me!'\n")
	return player_stats


def Castle(king_note):
    print("You stand inside the grand throne room of the royal castle. Sunlight pours through tall stained-glass windows, illuminating crimson banners and polished marble pillars. The King sits tensely on his throne, watching the heavy oak doors.\n")
    while True:
        action = proof_action("1. go to the front yards", "2. inspect the room more intently", "3. talk to the king again")

        if action == 1:
            return True, "front yards", king_note
        elif action == 2:
            return True, "treasure room", king_note
        elif action == 3:
            print("The King leans forward and lowers his voice. 'The thief likely fled through the town toward the dark caves beyond the wasteland. If you visit the town blacksmith, tell him I sent you—otherwise he does not take kindly to strangers.'\n")
            king_note = True


def frontYards():
    print("You step out into the castle's sprawling front yards. Stone pathways wind past neatly trimmed hedges, bubbling fountains, and armored guards standing watch along the high outer walls. Beyond the iron gates lies the open road.\n")
    while True:
        action = proof_action("1. go to the castle", "2. go to the crossroads", "3. inspect the area more intently")

        if action == 1:
            return True, "castle"
        elif action == 2:
            return True, "crossroads"
        elif action == 3:
            print("Looking closer at the dirt near the front gate, you spot fresh boot prints leading straight toward the crossroads. Whoever took the sword left in a hurry.\n")


def crossRoads(crossroads, bandit_knives, player_stats):
    print("You arrive at a dusty crossroads where four worn dirt paths meet beneath a creaking wooden signpost. Tall grass sways on either side of the road, offering plenty of hiding spots for an ambush.\n")

    if crossroads == False:
        print("Suddenly, A bandit jumps out from the overgrowth, eyeing you as he waits for your first move.")
        if combat(25, 7, 4, player_stats["health"], player_stats["damage"], player_stats["defense"]) == False:
            return True, "game over", bandit_knives, player_stats
    if bandit_knives == False:
        print("Lying in the dirt beside the defeated bandit is a pair of sleek, razor-sharp throwing knives with wrapped leather grips.\n")

    if input("type anything if you would like to pick up the bandit knives: "):
        print("\033[H\033[J", end="")
        bandit_knives = True
        player_stats["damage"] += 3
    else:
        print("\033[H\033[J", end="")

    while True:
        action = proof_action("1. go to the front yards", "2. go to the wasteland", "3. go to the town", "4. inspect the area more intently")

        if action == 1:
            return True, "front yards", bandit_knives, player_stats
        elif action == 2:
            return True, "wasteland", bandit_knives, player_stats
        elif action == 3:
            return True, "town", bandit_knives, player_stats
        elif action == 4:
            print("You examine the signpost and the tracks around it. One path leads toward the bustling town, while a scorched, barren trail winds off into the wasteland.\n")


def Wasteland():
    print("You enter the wasteland, a bleak expanse of cracked gray earth, jagged boulders, and dead, twisted trees. A dry wind howls across the desolate plains, kicking up clouds of ash and dust.\n")
    while True:
        action = proof_action("1. go to the cave entrance", "2. go to the crossroads", "3. inspect the area more intently")

        if action == 1:
            return True, "cave entrance"
        elif action == 2:
            return True, "crossroads"
        elif action == 3:
            print("Half-buried in the ash behind a jagged rock, you find a torn scrap of dark cloak snagged on a thorn—proof the thief passed through here heading toward the caves.\n")


def Town():
    print("You walk into a lively medieval town filled with cobblestone streets, timber-framed shops, and chattering merchants. Smoke rises from a stone forge at the far end of the square, while townsfolk bustle around the market stalls.\n")
    while True:
        action = proof_action("1. go to the cave entrance", "2. go to the crossroads", "3. go to blacksmith house", "4. inspect the area more intently")

        if action == 1:
            return True, "cave entrance"
        elif action == 2:
            return True, "crossroads"
        elif action == 3:
            return True, "blacksmith house"
        elif action == 4:
            print("While ducking into the town's public bathrooms to wash the road dust off your face, you notice a loose stone wall behind the washbasins—it slides open to reveal a hidden underground passage leading straight back to the castle's treasure room!\n")


def caveEntrance():
    print("You stand before the yawning mouth of a dark cavern carved into the base of a jagged cliff. Cold, damp air drifts out from the depths, carrying the faint echo of dripping water and heavy footsteps.\n")
    while True:
        action = proof_action("1. go to the wasteland", "2. go to town", "3. go to boss lair", "4. inspect the area more intently")

        if action == 1:
            return True, "wasteland"
        elif action == 2:
            return True, "town"
        elif action == 3:
            return True, "boss lair"
        elif action == 4:
            print("Scratch marks on the stone floor and flickering torchlight deeper inside the tunnel warn you that a dangerous foe awaits just ahead in the lair.\n")


def treasureRoom(player_stats):
    print("You slip into the castle's hidden treasure room, where stacks of gold coins, glittering jewels, and ancient artifacts gleam in the torchlight. Three enchanted pedestals stand in the center of the vault, humming with protective magic.\n")
    buff = proof_action("1. add 5 points to your health", "2. add 5 points to your damage", "3. add 5 points to your defense")
    if buff == 1:
        player_stats["health"] += 5
    elif buff == 2:
        player_stats["damage"] += 5
    elif buff == 3:
        player_stats["defense"] += 5

    while True:
        action = proof_action("1. go to the castle", "2. go to town", "3. inspect the area more intently")

        if action == 1:
            return True, "castle", player_stats
        elif action == 2:
            return True, "town", player_stats
        elif action == 3:
            print("Along the back wall of the vault, you notice a dusty stone doorway disguised as a bookshelf—a secret tunnel connecting directly to the town.\n")


def blacksmithHouse(king_note):
    if king_note == False:
        print("You push open the heavy door to the blacksmith's workshop. The burly blacksmith glares up from his glowing anvil, furious that an unannounced stranger barged into his home. Before you can explain, he swings his massive forging hammer and strikes you down for trespassing!\n")
        return True, "game over"

    print("You step into the heat of the blacksmith's workshop, where rows of gleaming blades hang along the soot-stained walls and sparks dance over a roaring forge. Seeing the King's sign of approval, the blacksmith gives you a gruff nod.\n")

    while True:
        action = proof_action("1. go to the boss lair", "2. go to town", "3. inspect the area more intently")

        if action == 1:
            return True, "boss lair"
        elif action == 2:
            return True, "town"
        elif action == 3:
            print("Looking around the workshop, you see blueprints of the royal sword pinned to the wall. The blacksmith mutters that he once forged the blade for the royal family years ago—and that its dark magic has driven many men mad with greed.\n")


def bossLair(boss_lair, sword, player_stats):
	print("You enter a massive underground chamber lit by blazing braziers. Pillars of rough stone rise into the shadows.\n")

	if boss_lair == False:
		print("At the far end of the cavern stands the master thief, gripping the King's stolen blade.")
		if combat(35, 10, 5, player_stats["health"], player_stats["damage"], player_stats["defense"]) == False:
			return True, "game over", sword, player_stats
	if sword == False:
		print("Resting on the stone floor beside the fallen boss is the King's legendary sword—a magnificent blade etched with glowing runes that pulse with an eerie, tempting energy.\n")
		if input("type anything if you would like to pick up the sword: "):
			print("\033[H\033[J", end="")
			print("As your fingers close around the hilt, a surge of immense power rushes through your veins—followed by a cold, dark whisper in the back of your mind. The sword is undeniably powerful, yet deeply corrupt.\n")
			sword = True
			player_stats["damage"] += 20
			player_stats["defense"] += 20
			player_stats["health"] += 20
		else:
			print("\033[H\033[J", end="")

	while True:
		action = proof_action("1. go to the blacksmith house", "2. go to the cave entrance", "3. inspect the area more intently")

		if action == 1:
			return True, "front yards", sword, player_stats
		elif action == 2:
			return True, "wasteland", sword, player_stats
		elif action == 3:
			print("You search the thief's lair and find discarded maps of the castle vaults and a hidden back tunnel leading out of the cavern.\n")


print("\033[H\033[J", end="")

while True:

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
	king_note = False
	
	player_stats = start()

	while True:

		if current_room == "castle":
			castle, current_room, king_note = Castle(king_note)

		elif current_room == "treasure room":
			treasure_room, current_room, player_stats = treasureRoom(player_stats)

		elif current_room == "front yards":
			front_yards, current_room = frontYards()

		elif current_room == "crossroads":
			crossroads, current_room, bandit_knives, player_stats = crossRoads(crossroads, bandit_knives, player_stats)

		elif current_room == "town":
			town, current_room = Town()

		elif current_room == "wasteland":
			wasteland, current_room = Wasteland()

		elif current_room == "cave entrance":
			cave_entrance, current_room = caveEntrance()

		elif current_room == "boss lair":
			boss_lair, current_room, sword, player_stats = bossLair(boss_lair, sword, player_stats)

		elif current_room == "blacksmith house":
			blacksmith_house, current_room = blacksmithHouse(king_note)

		elif current_room == "game over":
			print("\nDarkness closes in as your quest comes to an end. You Failed!!!\n")
			break

	if input("\nType something if you would like to play again: ") == "":
		print("\033[H\033[J", end="")
		break
	else:
		print("\033[H\033[J", end="")

print("Thanks For Playing!!!\n")
print("Made By Glenn Gudmunson")
