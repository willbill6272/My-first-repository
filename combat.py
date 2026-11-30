# combat.py
import random

def handle_weapon_attack(choice, state):
    if choice == "spear":
        if not state["weapon_unlocks"].get("spear", False):
            print("🔒 You haven't unlocked the spear yet!")
            return True
            
        damage = round(random.triangular(1, 5, 3))
        state["monsterhealth"] -= damage
        if damage == 5:
            print("💥 CRITICAL HIT: 5 max damage!")
        else:
            print(f"You hit the monster for {damage} damage! Monster HP: {state['monsterhealth']}")
            
    elif choice == "nunchucks":
        if not state["weapon_unlocks"].get("nunchucks", False):
            print("🔒 You haven't unlocked the nunchucks yet!")
            return True
            
        state["monsterhealth"] -= 1
        print("🥷 You flail the nunchucks around and graze the monster for 1 damage!")
        print(f"Monster HP: {state['monsterhealth']}")
        
    elif choice == "sword":
        if not state["weapon_unlocks"].get("sword", False):
            print("🔒 You haven't unlocked the sword yet!")
            return True
            
        damage = round(random.triangular(1, 10, 7))
        if damage == 10:
            state["monsterhealth"] -= damage
            print("💥 CRITICAL HIT: 10 max damage! Monster HP:", state["monsterhealth"])
        elif damage > 3:
            state["monsterhealth"] -= damage
            print(f"You hit the monster for {damage} damage! Monster HP: {state['monsterhealth']}")
        else:
            print(f"You rolled a {damage}... It bounced right off the monster's armor!")
            
    elif choice == "bow":
        if not state["weapon_unlocks"].get("bow", False):
            print("🔒 You haven't unlocked the bow yet!")
            return True
            
        bow_roll = random.randint(1, 10)
        if bow_roll == 1:
            self_damage = random.randint(10, 15)
            state["playerhealth"] -= self_damage
            print(f"🏹 You hit yourself for {self_damage} damage! Your HP: {state['playerhealth']}")
        elif 2 <= bow_roll <= 5:
            print("🏹 Your arrow missed completely!")
        else:
            damage = random.randint(10, 15)
            state["monsterhealth"] -= damage
            print(f"💥 DIRECT HIT for {damage} damage! Monster HP: {state['monsterhealth']}")
            
    return True

def monster_counter_attack(state):
    mdamage = round(random.triangular(1, 10, 5))
    state["playerhealth"] -= mdamage
    print(f"The monster hits you for {mdamage} damage. Your HP: {state['playerhealth']}")
