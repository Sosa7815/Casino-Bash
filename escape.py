#Casino map
#             |----------|
#             |          |  
#             |          |  
#             | Blackjack| 
#             |          |  
#   |---------|---    ---|-----------|
#   |         |          |           |
#   | Roulette    Main       Slots   |
#   |         |   Hall   |           |
#   |---------|----  ----|-----------|
#             |          |
#             | Entrance |
#             |          |
#             |----------|

import random

rooms = {
    "Entrance": {"pathways": {"w": "Main Hall"}, "open_with": ""},
    "Roulette": {"pathways": {"d": "Main Hall"}, "open_with": ""},
    "Blackjack": {"pathways": {"s": "Main Hall"}, "open_with": ""},
    "Slots": {"pathways": {"a": "Main Hall"}, "open_with": ""},
    "Main Hall": {
        "pathways": {
            "w": "Blackjack", 
            "a": "Roulette", 
            "d": "Slots",
            "s": "Entrance"
        }, 
        "open_with": ""},
}



START_LOCATION = "Entrance"

debt = 500
start_amount = 100
balance = start_amount


def print_location(location: str) -> None:
    """
    Print the description of the current location.
    
    Update this function to check whether the room exists in the rooms dictionary.
    
    If the room exists, print the current location (e.g., "You are in the Kitchen.")
    
    Otherwise, print "Unknown location."
    """
    if location in rooms:
        print(f"You are at the {location}.")
    else:
        print("Unknown location.")
        
def get_directions(location: str) -> dict[str, str]:
    """
    Return possible directions to move from the current location.
    
    Update this function to read the pathways from the dictionary and return
    the pathways dictionary without printing.
    
    Example return value: {'d': 'Hallway', 'w': 'Outside'}
    
    If the room is unknown, return an empty dict: {}
    """
    if location in rooms:
        return rooms[location]['pathways']
    else:
        return {}


def find_room_by_direction(location: str, direction: str) -> str:
    """
    Determine the new location based on the current location and direction.
    
    Modify this function to search the dictionary for the next room to navigate to based
    on the current location and direction provided.
    
    Return the new location after moving in the specified direction.
    
    If the current location is unknown, print "Unknown location." and return the
    original location. If the direction is invalid, print an error message and
    return the current location.
    """
    if location not in rooms:
        print('Unknown location.')
        return location 
    if direction in rooms[location]["pathways"]:
        return rooms[location]["pathways"][direction]
    else:
        print("Invalid Direction. Try Again.")
        return location





def place_bet():
    while True:
        bet = input(f"How much would you like to bet? (Enter 'c' to cancel): $")
        if bet.lower() == "c":
            return None
        try:
            bet = int(bet)
            if bet < 5:
                print("Invalid Input")
                continue
            elif bet > balance:
                print("Not Enough Cash.")
                continue
            break
        except ValueError:
            print("Error Wrong Input. Try Again.")
    return bet
    
    
    

def play_roulette():
    while True:
        color = input("choose Red or Black:")
        color = color.lower()

        if color == "red":
            break
        elif color == "black":
            break
        else:
            print("Sorry Try Again")

    winning_color = random.choice(["red", "black"])
    print(f"The roulette wheel landed on {winning_color}!")

    if winning_color == color:
        print("you won!")
        return True
    else:
        print("You lost.")
        return False
       
def play_slots():
    symbols = ["cherry", "lemon", "seven"]
    slot1 = random.choice(symbols)
    slot2 = random.choice(symbols)
    slot3 =  random.choice(symbols)

    print(f"{slot1} | {slot2} | {slot3}")

    if slot1 == slot2 and slot2 == slot3:
        print("You win!")
        return True
    else: 
        print("You lose. Try again")
        return False

def play_blackjack() -> bool:
    player_total = random.randint(1, 10) + random.randint(1, 10)
    dealer_total = random.randint(1, 10) + random.randint(1, 10)

    print(f"Your cards total: {player_total}")

    while True:
        choice = input("Hit or Stand:").lower()
        if choice == "hit":
            player_total += random.randint(1, 10)
            print(f"Your cards total: {player_total}")
            if player_total > 21:
                print("You Busted!")
                return False

        elif choice == "stand":
            break

        else:
            print("Invalid choice! Please enter Hit or Stand.")
            continue
    while dealer_total < 17:
            dealer_total += random.randint(1, 10)
            if dealer_total > 21:
                print("Dealer Busted! You Won!")
                return True
    print(f"Dealer Cards: {dealer_total} ")
    if player_total > dealer_total and player_total <= 21: 
        print("You Win!")
        return True
    elif player_total < dealer_total and dealer_total <= 21:
        print("Dealer Wins!")
        return False
    elif player_total == dealer_total and player_total <= 21 and dealer_total <= 21:
        print("Dealer Wins!")
        return False  
        
    


        
        



def game_loop(location: str) -> None:
    """
    Main game loop handling room navigation.
    Parameters:
    location (str): The starting location of the player.
    The function continuously prints the current location, retrieves possible directions,
    and prompts the player to choose a direction to move. The loop continues until the 
    player decides to exit by entering 'x'. The location is updated based on the player's 
    chosen direction.
    The function relies on the following helper functions:
    - print_location(location): Prints the current location.
    - get_directions(location): Retrieves possible directions from the current location (no printing).
    - The game loop is responsible for printing: "You can go: {<pathways dict>}" using the value returned by get_directions.
    - find_room_by_direction(location, chosen_direction): Finds the next room based on the current location and chosen direction.
    When the player exits, a message "Exited the game." is printed.
    """

    global balance
    previous_location = None

    while True:    
        print_location(location)
        print(f"Current Balance: ${balance}")

        if location != previous_location:
            if location == "Roulette":
                bet = place_bet()
                if bet is not None:
                    won = play_roulette()
                    if won is True:
                        balance += bet
                    else:
                        balance -= bet

            elif location == "Blackjack":
                bet = place_bet()
                if bet is not None:
                    won = play_blackjack()
                    if won is True:
                        balance += bet
                    else:
                        balance -= bet
                
            elif location == "Slots":
                bet = place_bet()
                if bet is not None:
                    won = play_slots()
                    if won is True:
                        balance += bet
                    else:
                        balance -= bet


            previous_location = location

        if balance >= debt:
            print("You Win! (*~*)")
            break

        if balance < 5:
                print("Game Over! You don't have enough money to continue. (*_*)")
                break

        available_directions = get_directions(location)
        print(f"You can go: {available_directions}")
        if location in ["Roulette", "Slots", "Blackjack"]:
            chosen_direction = input("Choose a direction to leave the room or, \n 'p' to play again, or 'x' to exit game:").lower()
        else:
            chosen_direction = input("Where do you want to go? ('x' to exit game.) ").lower()

        if chosen_direction  == 'x':
            print("Exited the game.")
            break
        if chosen_direction == "p" and location in ["Roulette", "Slots", "Blackjack"]:
            previous_location = None
            continue
        next_room = find_room_by_direction(location, chosen_direction)
        if next_room != location:
            if next_room == "Roulette":
                print("Welcome to Roulette!")
            if next_room == "Slots":
                print("Welcome to Slots!")
            if next_room == "Blackjack":
                print("Welcome to Blackjack!")

        location = next_room


def start_game() -> None:
    """
    Start the game.

    This function initializes the Escape Game by printing the game title to the console.
    It serves as the entry point for the game.
    """

    print("Casino Bash")
    print(f"You owe ${debt} and only have ${start_amount}. Pay off your debt before your wife returns from vacation.")
    

if __name__ == "__main__":
    start_game()
    game_loop(START_LOCATION)


