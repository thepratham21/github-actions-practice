import random
import time

def print_slow(text):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(0.02)
    print()

def show_status(player):
    print("\n" + "=" * 35)
    print(f"HERO: {player['name']} | HP: {player['hp']}/{player['max_hp']} | GOLD: {player['gold']}")
    print(f"INVENTORY: {', '.join(player['inventory']) if player['inventory'] else 'Empty'}")
    print("=" * 35 + "\n")

def explore_forest(player):
    print_slow("You venture deeper into the Whispering Woods...")
    event = random.choice(["goblin", "chest", "herb", "nothing"])
    
    if event == "goblin":
        print_slow("A sneaky Goblin jumps out from behind a bush!")
        fight_enemy(player, "Goblin", 30, 8, 15)
    elif event == "chest":
        found_gold = random.randint(15, 40)
        player["gold"] += found_gold
        print_slow(f"You found a hidden wooden chest containing {found_gold} gold!")
    elif event == "herb":
        print_slow("You found a glowing Healing Herb and added it to your bag.")
        player["inventory"].append("Healing Herb")
    else:
        print_slow("The forest is quiet. You find nothing of interest.")

def fight_enemy(player, enemy_name, enemy_hp, enemy_atk, reward_gold):
    while enemy_hp > 0 and player["hp"] > 0:
        print(f"\n{enemy_name} HP: {enemy_hp} | Your HP: {player['hp']}")
        action = input("Choose action - [A]ttack, [H]eal, or [R]un: ").strip().lower()
        
        if action == "a":
            dmg = random.randint(10, 18)
            if "Iron Sword" in player["inventory"]:
                dmg += 7
            enemy_hp -= dmg
            print_slow(f"You strike the {enemy_name} for {dmg} damage!")
        elif action == "h":
            if "Healing Herb" in player["inventory"]:
                player["inventory"].remove("Healing Herb")
                heal_amt = 25
                player["hp"] = min(player["max_hp"], player["hp"] + heal_amt)
                print_slow(f"You used a Healing Herb and recovered {heal_amt} HP!")
            else:
                print_slow("You don't have any Healing Herbs!")
                continue
        elif action == "r":
            if random.random() > 0.4:
                print_slow("You successfully escaped!")
                return
            else:
                print_slow("Failed to escape!")
        else:
            print_slow("Invalid choice! You hesitate.")

        if enemy_hp > 0:
            taken = random.randint(enemy_atk - 3, enemy_atk + 3)
            player["hp"] -= taken
            print_slow(f"The {enemy_name} hits you for {taken} damage!")

    if player["hp"] > 0:
        player["gold"] += reward_gold
        print_slow(f"Victory! You defeated the {enemy_name} and earned {reward_gold} gold.")

def visit_shop(player):
    print_slow("\nWelcome to the Village Merchant!")
    print("1. Healing Herb (15 gold) - Restores 25 HP")
    print("2. Iron Sword (40 gold) - Increases attack damage")
    print("3. Leave Shop")
    choice = input("What would you like to buy? (1/2/3): ").strip()
    
    if choice == "1" and player["gold"] >= 15:
        player["gold"] -= 15
        player["inventory"].append("Healing Herb")
        print_slow("Bought a Healing Herb!")
    elif choice == "2" and player["gold"] >= 40:
        if "Iron Sword" not in player["inventory"]:
            player["gold"] -= 40
            player["inventory"].append("Iron Sword")
            print_slow("Bought an Iron Sword!")
        else:
            print_slow("You already own an Iron Sword.")
    elif choice == "3":
        print_slow("You leave the shop.")
    else:
        print_slow("Not enough gold or invalid option.")

def main():
    print_slow("=== WELCOME TO TINY QUEST ===")
    name = input("Enter your hero's name: ").strip() or "Traveler"
    player = {"name": name, "hp": 100, "max_hp": 100, "gold": 25, "inventory": ["Healing Herb"]}

    while player["hp"] > 0:
        show_status(player)
        choice = input("Where to next? [1] Explore Forest  [2] Visit Shop  [3] Quit: ").strip()
        if choice == "1":
            explore_forest(player)
        elif choice == "2":
            visit_shop(player)
        elif choice == "3":
            print_slow("Thanks for playing!")
            break
        else:
            print_slow("Please enter 1, 2, or 3.")

    if player["hp"] <= 0:
        print_slow("\nGame Over! Your hero has fallen.")

if __name__ == "__main__":
    main()
