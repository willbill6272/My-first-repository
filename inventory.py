# inventory.py

def pickup(state, itempickup):
    for slot in state["inventory"]:
        if state["inventory"][slot] == "empty":
            state["inventory"][slot] = itempickup
            print(f"Added {itempickup} to {slot}!")
            return
    print("Inventory is full!")
