import random

player = {"name": "Hero", "potions": 3, "hp": 50, "money": 0, "sword_damage": 0}
monsters = [{"name": "Goblin", "hp": 39},
           {"name": "Orb", "hp": 30},
           {"name": "doctor evil", "hp": 25}
           ]

def attack(attacker, defender):
    crit = random.randint(1, 5)
    damage = random.randint(5, 15)+ attacker.get("sword_damage", 0)

    if crit == 1:
        damage *= 2
        print("critical HIT!")
        
    defender["hp"] -= damage
    print(attacker["name"], "hits", defender["name"], "for", damage, "damage!")

def heal(character):
    amount = 10
    character["hp"] += amount
    print(character["name"], "heals for", amount, "HP!")

def shop(player):
    while True:
            print(f"You have {player['money']}$")
            print(f"Your sword strength is {player['sword_damage']}/100")
            print(f"Your healt is {player['hp']}/100")
            print("\n 3$ for a potion \n 5$ for a sword upgrade")
            choice = input("\nP=potion, S=sword upgrades or type exit: ")

            if choice == "p":
                if player["money"] >= 3:
                    player["money"] -=3
                    player["potions"] +=1
                else:
                    print("Not enough money")
            if choice == "s":
                if player["money"] >= 5:
                    player ["money"] -=5
                    player["sword_damage"] +=5
                else: 
                    print("Not enough money")
            if choice == "exit":
                break

for monster in monsters:
    print(f"\n--- A wild {monster['name']} appears! ---")
    while player["hp"] > 0 and monster["hp"] > 0:
        choice = input("\nPress Enter to attack, or 'h' to heal: ")

        if choice == "h":
            if player["potions"] > 0:
                heal(player)
                player["potions"] -= 1
                print(f"{player['potions']} potions left!")
            else:
                print("No potions left bitch")

        else:
            attack(player, monster)

        if monster["hp"] > 0:
            attack(monster, player)
            print(f"HP -> Hero: {player['hp']} | {monster['name']}: {monster['hp']}")
    if player["hp"] <= 0:
        break
    player["money"] +=10
    shop(player)





if player["hp"] > 0:
    print("\nYou defeated all the monsters")
else:
    print("\nGame Over!")
