# GLENN GUDMUNSON final project

import random
import time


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
corrupt = 0

corruption_phrases = ["You feel the blade's dark pull tugging at your mind without pause, making even simple tasks like traveling between lands feel heavy and exhausting.", "The sword never stops pushing you toward malice, and its growing influence is starting to get in the way of basic things like journeying to new areas.", "A relentless urge toward darkness radiates from the weapon, clouding your focus and turning everyday travel across the realm into a struggle.", "The sword's constant push toward evil is wearing you down, making even routine travel through the realm harder than it should be."]



def corruptText(text):
    if sword:
        text_list = list(text)
        for i in range(corrupt):
            random_char = random.randint(32, 126)
            random_index = random.randint(0, len(text_list)-1)
            text_list[random_index] = chr(random_char)
        print(f'\n{"".join(text_list)}')
        time.sleep(random.random()/3)
    else:
        print(text)


def proof_action(*args):

    corruptText("What action would you like to take")

    for x in args:
        corruptText(f"\n{x}")

    while True:
        try:
            action = int(input("\nPlease input the number of your choice here: "))
        except:
            corruptText("\nThat is not a number. Please Try Again!")
        else:
            if action >= 1 and action <= len(args):
                print("\033[H\033[J", end="")
                break
            else:
                corruptText("\nThat is not one of the options. Please Try Again!")

    return action


def combat(monster_health, monster_damage, monster_defense, player_health, player_damage, player_defense):

    og_monster_health = monster_health
    monster_defense_buff = 0

    og_player_health = player_health
    defense_buff = 0

    while True:
        defense_buff = 0
        action = proof_action("1. attack", "2. drink a health potion(earn 8-13 health back)", "3. prepare for opponent attack(add 5 defense for opponent's next turn)")

        if action == 1:
            monster_health -= random.randint(1, 8) + player_damage - monster_defense - monster_defense_buff
        elif action == 2:
            player_health += random.randint(8, 13)
            if player_health > og_player_health:
                player_health = 30
        elif action == 3:
            defense_buff += 5

        if monster_health <= 0:
            corruptText("\nYour final strike lands true! Your enemy collapses to the ground. You won the battle!!!\n")
            return True


        corruptText(f"Your health: {player_health}\nMonster Health: {monster_health}")

        time.sleep(random.random()+1)

        monster_action = random.randint(1, 6)

        monster_defense_buff = 0

        if monster_action == 1 or monster_action == 2 or monster_action == 3:
            player_health -= random.randint(1, 8) + monster_damage - player_defense - defense_buff
            corruptText("Your opponent chooses to strike!")
        elif monster_action == 4:
            monster_health += random.randint(5, 10)
            if monster_health > og_monster_health:
                monster_health = og_monster_health
            corruptText("Your opponent decides to drink a health potion!")
        elif monster_action == 5 or monster_action == 6:
            monster_defense_buff += 5
            corruptText("Your opponent chooses to prepare for your next attack!")

        if player_health <= 0:
            return False

        corruptText(f"Your health: {player_health}\nMonster Health: {monster_health}")

        time.sleep(random.random()+1)


def start():

    while True:
        try:
            fighter_type = int(input("""what type of fighter are you? Please Input a Number
    1. warrior
    2. rogue
    3. mage
    """))
        except:
            corruptText("Please Input A Number")
        else:
            if fighter_type >= 1 and fighter_type <= 3:
                break
            else:
                corruptText("That is not one of the options. Please Try Again")

    print("\033[H\033[J", end="")

    if fighter_type == 1:
        player_stats = {
            "health": 30,
            "damage": 8,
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
            "damage": 8,
            "defense": 4
        }

    corruptText(f'\nGreat Choice! Here are your stats:\n\nHealth:{player_stats["health"]}\nDamage:{player_stats["damage"]}\nDefense:{player_stats["defense"]}\n')

    corruptText("You kneel before the golden throne as the King paces anxiously across the marble floor. 'A cunning thief has breached our vaults and stolen my ancestral sword!' he declares. 'Its blade holds an ancient, terrible power—if left in the wrong hands, it will doom us all. Track the thief across the realm and return the sword to me!'\n")
    return player_stats


def Castle(king_note, sword, player_stats):
    corruptText("You stand inside the grand throne room of the royal castle. Sunlight pours through tall stained-glass windows, illuminating crimson banners and polished marble pillars. The King sits tensely on his throne, watching the heavy oak doors.\n")
    while True:
        action = proof_action("1. go to the front yards", "2. inspect the room more intently", "3. talk to the king")
        if action == 1:
            return True, "front yards", king_note, sword, player_stats
        elif action == 2:
            corruptText("You notice a crooked painting that is placed majestically on the wall. You push it to the side a little and find a long, dark hallway hidden behind it.")
            return True, "treasure room", king_note, sword, player_stats
        elif action == 3:
            if sword:
                corruptText("You've brought me my sword! I shouldn't be surprised, seeing your brave appearance. Please, bring me my weapon, and I will see that you are handsomely rewarded.")
                action = proof_action("1. give the sword to the king", "2. keep the sword")
                if action == 1:
                    corruptText("Thank you, young man. After much thought, I have decided to marry you to my wonderful daughter, Genevieve. You are now free of my expectations and may go anywhere you want.")
                    sword = False
                    player_stats["damage"] -= 20
                    player_stats["defense"] -= 20
                    player_stats["health"] -= 20
                elif action == 2:
                    corruptText("You stand before the golden throne, your fingers tightening around the pulsing hilt of the stolen sword. As the King reaches out to reclaim his ancestral blade, a surge of dark magic floods your mind, twisting your loyalty into ruthless ambition. Instead of kneeling, you step forward, seize the King's crown right off his brow, and place it upon your own head. Consumed by the blade's evil, you cast the ruler aside and plunge the realm into darkness.")
                    return True, "game over", king_note, sword, player_stats
            else:
                corruptText("The King leans forward and lowers his voice. 'The thief likely fled through the town toward the dark caves beyond the wasteland. If you visit the town blacksmith, tell him I sent you—otherwise he does not take kindly to strangers.'\n")
                king_note = True


def frontYards():
    corruptText("You step out into the castle's sprawling front yards. Stone pathways wind past neatly trimmed hedges, bubbling fountains, and armored guards standing watch along the high outer walls. Beyond the iron gates lies the open road.\n")
    while True:
        action = proof_action("1. go to the castle", "2. go to the crossroads", "3. inspect the area more intently")

        if action == 1:
            return True, "castle"
        elif action == 2:
            return True, "crossroads"
        elif action == 3:
            corruptText("Looking closer at the dirt near the front gate, you spot fresh boot prints leading straight toward the crossroads. Whoever took the sword left in a hurry.\n")


def crossRoads(crossroads, bandit_knives, player_stats):
    corruptText("You arrive at a dusty crossroads where four worn dirt paths meet beneath a creaking wooden signpost. Tall grass sways on either side of the road, offering plenty of hiding spots for an ambush.\n")

    if crossroads == False:
        corruptText("Suddenly, A bandit jumps out from the overgrowth, eyeing you as he waits for your first move.")
        if combat(25, 4, 4, player_stats["health"], player_stats["damage"], player_stats["defense"]) == False:
            corruptText("the bandit deals its final blow and you fall to the ground")
            return True, "game over", bandit_knives, player_stats
    if bandit_knives == False:
        corruptText("Lying in the dirt beside the defeated bandit is a pair of sleek, razor-sharp throwing knives with wrapped leather grips.\n")

        if input("type anything if you would like to pick up the bandit knives: "):
            print("\033[H\033[J", end="")
            bandit_knives = True
            player_stats["damage"] += 3
            corruptText("You just got 3 more points to your damage!")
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
            corruptText("You examine the signpost and the tracks around it. One path leads toward the bustling town, while a scorched, barren trail winds off into the wasteland.\n")


def Wasteland():
    corruptText("You enter the wasteland, a bleak expanse of cracked gray earth, jagged boulders, and dead, twisted trees. A dry wind howls across the desolate plains, kicking up clouds of ash and dust.\n")
    while True:
        action = proof_action("1. go to the cave entrance", "2. go to the crossroads", "3. inspect the area more intently")

        if action == 1:
            return True, "cave entrance"
        elif action == 2:
            return True, "crossroads"
        elif action == 3:
            corruptText("Half-buried in the ash behind a jagged rock, you find a torn scrap of dark cloak snagged on a thorn—proof the thief passed through here heading toward the caves.\n")


def Town():
    corruptText("You walk into a lively medieval town filled with cobblestone streets, timber-framed shops, and chattering merchants. Smoke rises from a stone forge at the far end of the square, while townsfolk bustle around the market stalls.\n")
    while True:
        action = proof_action("1. go to the cave entrance", "2. go to the crossroads", "3. go to blacksmith house", "4. inspect the area more intently")

        if action == 1:
            return True, "cave entrance"
        elif action == 2:
            return True, "crossroads"
        elif action == 3:
            return True, "blacksmith house"
        elif action == 4:
            corruptText("While ducking into the town's public bathrooms to wash the road dust off your face, you notice a loose stone wall behind the washbasins—it slides open to reveal a hidden underground passage leading straight back to the castle's treasure room!\n")
            return True, "treasure room"


def caveEntrance():
    corruptText("You stand before the yawning mouth of a dark cavern carved into the base of a jagged cliff. Cold, damp air drifts out from the depths, carrying the faint echo of dripping water and heavy footsteps.\n")
    while True:
        action = proof_action("1. go to the wasteland", "2. go to town", "3. go to boss lair", "4. inspect the area more intently")

        if action == 1:
            return True, "wasteland"
        elif action == 2:
            return True, "town"
        elif action == 3:
            return True, "boss lair"
        elif action == 4:
            corruptText("Scratch marks on the stone floor and flickering torchlight deeper inside the tunnel warn you that a dangerous foe awaits just ahead in the lair.\n")


def treasureRoom(player_stats, treasure_room):
    corruptText("You slip into the castle's hidden treasure room, where stacks of gold coins, glittering jewels, and ancient artifacts gleam in the torchlight. Three enchanted pedestals stand in the center of the vault, humming with protective magic.\n")
    if treasure_room == False:
        buff = proof_action("1. Use the first pedestal to add 10 points to your health", "2. Use the second pedestal to add 5 points to your damage", "3. Use the third pedestal to add 5 points to your defense")
        if buff == 1:
            player_stats["health"] += 10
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
            corruptText("Along the back wall of the vault, you notice a dusty stone doorway disguised as a bookshelf—a secret tunnel connecting directly to the town.\n")


def blacksmithHouse(king_note, player_stats, blacksmith_house):
    if king_note == False and blacksmith_house == False:
        corruptText("You push open the heavy door to the blacksmith's workshop. The burly blacksmith glares up from his glowing anvil, furious that an unannounced stranger barged into his home. Before you can explain, he begins to fight you with his massive hammer, catching you off guard.\n")
        if combat(30, 9, 9, player_stats["health"], player_stats["damage"], player_stats["defense"]) == False:
            corruptText("Your opponent deals a final blow and you fall to the ground")
            return True, "game over", player_stats
    elif sword and blacksmith_house == False:
        corruptText("You push open the heavy door to the blacksmith's workshop. The burly blacksmith glares up from his glowing anvil, furious that an unannounced stranger barged into his home. He notices the large sword you carry on your back and immediately recognizes it. He instantly jumps over his table, surprising you with his agility, and begins to fight you\n")
        if combat(31, 8, 9, player_stats["health"], player_stats["damage"], player_stats["defense"]) == False:
            corruptText("Your opponent deals a final blow and you fall to the ground")
            return True, "game over", player_stats
    elif blacksmith_house == False:
        corruptText("You step into the heat of the blacksmith's workshop, where rows of gleaming blades hang along the soot-stained walls and sparks dance over a roaring forge. Seeing the King's sign of approval, the blacksmith gives you a gruff nod, as he rewards you with a new weapon. You just gained 5 damage!\n")
        player_stats["damage"] += 5
    while True:
        action = proof_action("1. go to the boss lair", "2. go to town", "3. inspect the area more intently")

        if action == 1:
            return True, "boss lair", player_stats
        elif action == 2:
            return True, "town", player_stats
        elif action == 3:
            corruptText("Looking around the workshop, you see blueprints of the royal sword pinned to the wall. The blacksmith mutters that he once forged the blade for the royal family years ago—and that its dark magic has driven many men mad with greed.\n")

def bossLair(boss_lair, sword, player_stats):
    corruptText("You enter a massive underground chamber lit by blazing braziers. Pillars of rough stone rise into the shadows.\n")

    if boss_lair == False:
        corruptText("At the far end of the cavern stands the master thief, gripping the King's stolen blade.")
        if combat(40, 11, 7, player_stats["health"], player_stats["damage"], player_stats["defense"]) == False:
            corruptText("The theif deals a final blow and you fall to the ground")
            return True, "game over", sword, player_stats
    if sword == False:
        corruptText("Resting on the stone floor beside the fallen boss is the King's legendary sword—a magnificent blade etched with glowing runes that pulse with an eerie, tempting energy.\n")
        if input("type anything if you would like to pick up the sword: "):
            print("\033[H\033[J", end="")
            corruptText("As your fingers close around the hilt, a surge of immense power rushes through your veins—followed by a cold, dark whisper in the back of your mind. The sword is undeniably powerful, yet deeply corrupt.\n")
            sword = True
            player_stats["damage"] += 20
            player_stats["defense"] += 20
            player_stats["health"] += 20
            corruptText("While equipping this sword you gain 20 points to all of your stats!")
        else:
            print("\033[H\033[J", end="")

    while True:
        action = proof_action("1. go to the blacksmith house", "2. go to the cave entrance", "3. inspect the area more intently")

        if action == 1:
            return True, "blacksmith house", sword, player_stats
        elif action == 2:
            return True, "cave entrance", sword, player_stats
        elif action == 3:
            corruptText("You search the thief's lair and find discarded maps of the castle vaults and a hidden back tunnel leading out of the cavern.\n")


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
    corrupt = 0

    player_stats = start()

    while True:

        if current_room == "castle":
            castle, current_room, king_note, sword, player_stats = Castle(king_note, sword, player_stats)

        elif current_room == "treasure room":
            treasure_room, current_room, player_stats = treasureRoom(player_stats, treasure_room)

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
            blacksmith_house, current_room, player_stats = blacksmithHouse(king_note, player_stats, blacksmith_house)

        elif current_room == "game over":
            print("\nDarkness closes in as your quest comes to an end. You Failed!!!\n")
            break

        if sword:
            corruptText(random.choice(corruption_phrases))
            corrupt += 2
        else:
            corrupt = 0

        if corrupt >= 20:
            print("The weapon corrupted you too much and you died.")
            current_room = "game over"

    if input("\nType something if you would like to play again: ") == "":
        print("\033[H\033[J", end="")
        break
    else:
        print("\033[H\033[J", end="")

print("Thanks For Playing!!!\n")
print("Made By Glenn Gudmunson")
