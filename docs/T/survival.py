import random
import time

def play_game():
    # Game State Variables
    state = {
        "day": 1,
        "food": 10,
        "money": 5,
        "energy": 5,
        "location": "Home",
        "game_over": False
    }

    # Game constants
    FOOD_GAIN = random.choice([3, 4, 5, 6])
    ENERGY_LOSS_FARM = 4 if FOOD_GAIN > 4 else 2
    DAILY_FOOD_CONSUMPTION = 2

    print("\n🌾 Welcome to Survive the Farm!")
    print("You have 50 days to survive managing food, money, and energy.")
    print(f"Your farm yields {FOOD_GAIN} food per harvest.")
    print("You can travel freely between Home, Farm, and Town.")
    print("Major actions (Farm, Work, Rest) end the day.\n")

    while state["day"] <= 50 and not state["game_over"]:
        print(f"\n--- Day {state['day']} ---")
        print(f"Location: {state['location']}")
        print(f"Food: {state['food']} | Money: ${state['money']} | Energy: {state['energy']}")

        # Location Logic
        action_taken = False
        
        if state["location"] == "Home":
            action_taken = location_home(state)
        elif state["location"] == "Farm":
            action_taken = location_farm(state, FOOD_GAIN, ENERGY_LOSS_FARM)
        elif state["location"] == "Town":
            action_taken = location_town(state)

        # End of Day Processing (only if an action passed the day)
        if action_taken:
            end_of_day(state, DAILY_FOOD_CONSUMPTION)

    if not state["game_over"]:
        print("\n🎉 You survived all 50 days! Well done!")
        print(f"Final Stats - Food: {state['food']}, Money: ${state['money']}, Energy: {state['energy']}")


def location_home(state):
    print("\nActions:")
    print("1. Rest (Ends Day, +3 Energy)")
    print("2. Travel to Farm")
    print("3. Travel to Town")
    
    choice = input("Choose an action (1-3): ")
    
    if choice == "1":
        state["energy"] += 3
        print("You rested and gained 3 energy.")
        return True # Day passes
    elif choice == "2":
        state["location"] = "Farm"
        print("You walk to the Farm.")
        return False
    elif choice == "3":
        state["location"] = "Town"
        print("You walk to Town.")
        return False
    else:
        print("Invalid choice.")
        return False

def location_farm(state, food_gain, energy_loss):
    print("\nActions:")
    print(f"1. Farm (Ends Day, -{energy_loss} Energy, +{food_gain} Food)")
    print("2. Travel to Home")
    print("3. Travel to Town")

    choice = input("Choose an action (1-3): ")

    if choice == "1":
        if state["energy"] >= energy_loss:
            state["food"] += food_gain
            state["energy"] -= energy_loss
            print(f"You farmed with excellency and gained {food_gain} food.")
            return True # Day passes
        else:
            print("Not enough energy to farm! Go rest at home.")
            return False
    elif choice == "2":
        state["location"] = "Home"
        print("You walk back Home.")
        return False
    elif choice == "3":
        state["location"] = "Town"
        print("You walk to Town.")
        return False
    else:
        print("Invalid choice.")
        return False

def location_town(state):
    print("\nActions:")
    print("1. Work (Ends Day, -2 Energy, +$4)")
    print("2. Market (Buy Food/Energy)")
    print("3. Travel to Home")
    print("4. Travel to Farm")

    choice = input("Choose an action (1-4): ")

    if choice == "1":
        if state["energy"] >= 2:
            state["energy"] -= 2
            state["money"] += 4
            print("You worked in town and earned $4.")
            return True # Day passes
        else:
            print("Not enough energy to work! Go rest.")
            return False
    elif choice == "2":
        visit_market(state)
        return False
    elif choice == "3":
        state["location"] = "Home"
        print("You walk back Home.")
        return False
    elif choice == "4":
        state["location"] = "Farm"
        print("You walk to the Farm.")
        return False
    else:
        print("Invalid choice.")
        return False

def visit_market(state):
    print("\n--- Town Market ---")
    print(f"Money: ${state['money']}")
    print("1. Buy Food ($3 for 2 Food)")
    print("2. Buy Energy Drink ($5 for 3 Energy)")
    print("3. Leave Market")

    choice = input("What would you like to buy? ")

    if choice == "1":
        if state["money"] >= 3:
            state["money"] -= 3
            state["food"] += 2
            print("You bought some fresh bread.")
        else:
            print("Not enough money!")
    elif choice == "2":
        if state["money"] >= 5:
            state["money"] -= 5
            state["energy"] += 3
            print("You chugged an energy drink and feel revitalized!")
        else:
            print("Not enough money!")
    elif choice == "3":
        print("You leave the market.")
    else:
        print("Invalid choice.")

def end_of_day(state, daily_food_consumption):
    # Daily Event
    event = random.choice(["nothing", "losemoney", "bonus"])
    if event == "losemoney":
        loss = random.randint(1, 3)
        if state["money"] > 0:
            actual_loss = min(state["money"], loss)
            state["money"] -= actual_loss
            print(f"Oh no! You lost ${actual_loss} in a hole in your pocket.")
    elif event == "bonus":
        bonus_type = random.choice(["money", "food"])
        if bonus_type == "money":
            state["money"] += 5
            print("You found $5 on the ground!")
        else:
            state["food"] += 3
            print("You found a stash of berries (+3 Food).")
    else:
        print("The night passes quietly.")

    # Consumption
    state["food"] -= daily_food_consumption
    print(f"You ate {daily_food_consumption} food for the day.")

    # Check Game Over Conditions
    if state["food"] < 0:
        print("You ran out of food and starved. Game Over.")
        state["game_over"] = True
    elif state["energy"] <= 0:
        print("You collapsed from exhaustion. Game Over.")
        state["game_over"] = True
    
    # Advance Day
    state["day"] += 1
    time.sleep(1)

if __name__ == "__main__":
    while True:
        play_game()
        again = input("\nWould you like to play again? (yes/no): ").lower()
        if again != "yes":
            print("Thank you for playing! Goodbye.")
            break
