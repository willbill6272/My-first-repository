# market.py
available_items = {
    1: {"name": "Health Potion", "price": 15, "description": "Restores health in a pinch."},
    2: {"name": "Mysterious Necklace", "price": 50, "description": "A mysterious man offers you a simple chain necklace."},
}

def pickup(state, itempickup):
    for slot in state["inventory"]:
        if state["inventory"][slot] == "empty":
            state["inventory"][slot] = itempickup
            print(f"Added {itempickup} to {slot}!")
            return
    print("Inventory is full!")

def market(state):
    print("\n=== 🛒 WELCOME TO THE MARKETPLACE ===")
    print("Here you can buy items using your gold!")
    for item_key, data in available_items.items():
        print(f"[{item_key}] {data['name']} - 💰 {data['price']}g")
        print(f"    \"{data['description']}\"")
    print("=====================================")
    
    choice = input("Enter the number of the item you want to buy (or press Enter to exit): ")
    
    if choice == "1":
        if state["goldcount"] >= 15:
            state["goldcount"] -= 15
            pickup(state, "potion")
            print("🎉 Purchased Health Potion!")
        else:
            print("❌ You don't have enough gold!")
    elif choice == "2":
        if state["goldcount"] >= 50:
            state["goldcount"] -= 50
            pickup(state, "necklace")
            print("🎉 Purchased Mysterious Necklace!")
        else:
            print("❌ You don't have enough gold!")
    else:
        print("Leaving the marketplace...")
```[cite: 7]

---

### Step 2: Create `combat.py`
Isolate the complex weapon attack calculations and monster turns into their own module:

```python
# combat.py
import random
from market import pickup

def handle_attack(state, weapon_choice):
    if weapon_choice == "spear":
        if not state["weapon_unlocks"].get("spear", False):
            print("🔒 You haven't unlocked the spear yet!")
            return True
            
        damage = round(random.triangular(1, 5, 3))
        state["monsterhealth"] -= damage
        if damage == 5:
            print("💥 CRITICAL HIT: 5 max damage!")
        else:
            print(f"You hit the monster for {damage} damage! Monster HP: {state['monsterhealth']}")
            
    elif weapon_choice == "nunchucks":
        if not state["weapon_unlocks"].get("nunchucks", False):
            print("🔒 You haven't unlocked the nunchucks yet!")
            return True
            
        state["monsterhealth"] -= 1
        print("🥷 You flail the nunchucks around and graze the monster for 1 damage!")
        print(f"Monster HP: {state['monsterhealth']}")
        
    elif weapon_choice == "sword":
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
            
    elif weapon_choice == "bow":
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

def monster_turn(state):
    mdamage = round(random.triangular(1, 10, 5))
    state["playerhealth"] -= mdamage
    print(f"The monster hits you for {mdamage} damage. Your HP: {state['playerhealth']}")
```[cite: 7]

---

### Step 3: Streamline `engine.py`
Now your `engine.py` file becomes much shorter, cleaner, and easier to read because it only handles flow control:

```python
# engine.py
from save_system import save_game
from market import market, pickup
from combat import handle_attack, monster_turn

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
            handle_attack(state, X)
        elif X == "market":
            market(state)
            continue
        elif X == "save":
            save_game(state)
            continue
        elif X == "no":
            print("You fled the battle!")
            break
        elif X == "quit" or X == "exit":
            if input("Are you sure you want to quit? (yes/no): ").strip().lower() == "yes":
                print("Thanks for playing!")
                break
            else:
                continue
        else:
            print("Invalid input!")
            continue

        # Check if player killed themselves with a bow
        if state["playerhealth"] <= 0:
            print("\n💀 GAME OVER! You killed yourself.")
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
        monster_turn(state)

        if state["playerhealth"] <= 0:
            print("\n💀 GAME OVER! You perished.")
            break
