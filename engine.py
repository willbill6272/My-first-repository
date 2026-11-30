# engine.py
from save_system import save_game
from shop import open_market
from combat import handle_weapon_attack, monster_counter_attack
from inventory import pickup

def run_game(state):
    playeralive = True
    
    while playeralive:
        longtext = f"""\nattack? (spear, sword, bow, nunchucks),
or type "market" to shop, "save", "quit",
Inventory: {state['inventory']}
Weapons: {state['weapon_unlocks']}
Gold: {state['goldcount']}g: """

        X = input(longtext).strip().lower()
        if X == "nunchuck":
            X = "nunchucks"
            
        if X in ["spear", "sword", "bow", "nunchucks"]:
            handle_weapon_attack(X, state)
        elif X == "market":
            open_market(state)
            continue
        elif X == "save":
            save_game(state)
            continue
        elif X == "no" or X == "quit" or X == "exit":
            if X != "no" and input("Are you sure you want to quit? (yes/no): ").strip().lower() != "yes":
                continue
            print("Exiting game...")
            break
        else:
            print("Invalid input!")
            continue

        # Check if player died from self-inflicted damage (like the bow glitch)
        if state["playerhealth"] <= 0:
            print("\n💀 GAME OVER! You perished.")
            break

        # Check if monster died
        if state["monsterhealth"] <= 0:
            print("\n🏆 VICTORY! You slaughtered the beast!")
            pickup(state, "potion")
            state["weapon_unlocks"]["spear"] = True
            state["goldcount"] += 10
            print("💰 You found 10 gold pieces!")
            save_game(state)
            break

        # Monster Counter-Attack
        monster_counter_attack(state)

        if state["playerhealth"] <= 0:
            print("\n💀 GAME OVER! You perished.")
            break
