import random
import os
# Mansion Layout
# 0 = empty, 1 = square, 2 = door, 3 = wall, 4 = room name display position
HEIGHT = 25
WIDTH = 24
BOARD_LAYOUT = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [3, 3, 3, 3, 3, 3, 0, 1, 1, 1, 3, 3, 3, 3, 1, 1, 1, 0, 3, 3, 3, 3, 3, 3],
    [3, 0, 0, 0, 0, 3, 1, 1, 3, 3, 3, 0, 0, 3, 3, 3, 1, 1, 3, 0, 0, 0, 0, 3],
    [3, 4, 0, 0, 0, 3, 1, 1, 3, 0, 0, 0, 0, 0, 0, 3, 1, 1, 3, 4, 0, 0, 0, 3],
    [3, 0, 0, 0, 0, 3, 1, 1, 3, 0, 4, 0, 0, 0, 0, 3, 1, 1, 2, 3, 0, 0, 3, 3],
    [3, 3, 0, 0, 0, 3, 1, 1, 2, 0, 0, 0, 0, 0, 0, 2, 1, 1, 1, 3, 3, 3, 3, 0],
    [0, 3, 3, 3, 2, 3, 1, 1, 3, 0, 0, 0, 0, 0, 0, 3, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 3, 2, 3, 3, 3, 3, 2, 3, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 3, 3, 3, 3, 3],
    [3, 3, 3, 3, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 0, 0, 0, 0, 3],
    [3, 0, 0, 0, 3, 3, 3, 3, 1, 1, 3, 3, 3, 3, 3, 1, 1, 1, 3, 4, 0, 0, 0, 3],
    [3, 0, 0, 0, 0, 0, 0, 3, 1, 1, 3, 0, 0, 0, 3, 1, 1, 1, 3, 0, 0, 0, 0, 3],
    [3, 4, 0, 0, 0, 0, 0, 2, 1, 1, 3, 0, 0, 0, 3, 1, 1, 1, 3, 3, 3, 3, 2, 3],
    [3, 0, 0, 0, 0, 0, 0, 3, 1, 1, 3, 0, 0, 0, 3, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [3, 0, 0, 0, 0, 0, 0, 3, 1, 1, 3, 0, 0, 0, 3, 1, 1, 1, 3, 3, 2, 3, 3, 0],
    [3, 3, 3, 3, 3, 3, 2, 3, 1, 1, 3, 0, 0, 0, 3, 1, 1, 3, 3, 0, 0, 0, 3, 3],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 3, 3, 3, 3, 1, 1, 2, 0, 4, 0, 0, 0, 3],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 3, 0, 0, 0, 3, 3],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 3, 3, 2, 2, 3, 3, 1, 1, 1, 3, 3, 3, 3, 3, 0],
    [3, 3, 3, 3, 3, 3, 2, 1, 1, 3, 0, 0, 0, 0, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [3, 0, 0, 0, 0, 0, 3, 1, 1, 3, 0, 0, 0, 0, 2, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [3, 0, 4, 0, 0, 0, 3, 1, 1, 3, 0, 4, 0, 0, 3, 1, 1, 2, 3, 3, 3, 3, 3, 3],
    [3, 0, 0, 0, 0, 0, 3, 1, 1, 3, 0, 0, 0, 0, 3, 1, 1, 3, 0, 4, 0, 0, 0, 3],
    [3, 0, 0, 0, 0, 3, 3, 1, 1, 3, 3, 3, 3, 3, 3, 1, 1, 3, 3, 0, 0, 0, 0, 3],
    [3, 3, 3, 3, 3, 3, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 3, 3, 3, 3, 3, 3],
]

class Door:
    def __init__(self, position, direction, room):
        self.position = position
        self.direction = direction
        self.room = room
DOORS = [
    Door((4, 18), "down", "Conservatory"),
    Door((5, 8), "left", "Ballroom"),
    Door((5, 15), "right", "Ballroom"),
    Door((6, 4), "down", "Kitchen"),
    Door((7, 9), "down", "Ballroom"),
    Door((7, 14), "down", "Ballroom"),
    Door((9, 18), "left", "Billiard Room"),
    Door((12, 7), "right", "Dining Room"),
    Door((12, 22), "down", "Billiard Room"),
    Door((14, 20), "up", "Library"),
    Door((15, 6), "down", "Dining Room"),
    Door((16, 17), "left", "Library"),
    Door((18, 11), "up", "Hall"),
    Door((18, 12), "up", "Hall"),
    Door((19, 6), "up", "Lounge"),
    Door((20, 14), "right", "Hall"),
    Door((21, 17), "up", "Study")
]

class Room:
    def __init__(self, name, name_position, doors):
        self.name = name
        self.name_position = name_position
        self.doors = doors
ROOMS = [
    Room("Kitchen", (3, 1), [3]),
    Room("Conservatory", (3, 19), [0]),
    Room("Ballroom", (4, 10), [1,2,4,5]),
    Room("Billiard Room", (10, 19), [6,8]),
    Room("Dining Room", (12, 1), [7, 10]),
    Room("Library", (16, 19), [9, 11]),
    Room("Lounge", (21, 2), [14]),
    Room("Hall", (21, 11), [12, 13, 15]),
    Room("Study", (22, 19), [16])
]

# The board I use has no adjacent rooms
SECRET_PASSAGES = {
    "Kitchen": "Study",
    "Study": "Kitchen",
    "Lounge": "Conservatory",
    "Conservatory": "Lounge",
}

# Character definition
class Character:
    def __init__(self, name, color, location):
        self.name = name
        self.color = color
        self.location = location
        self.cards = []
        self.room = None
        self.lose = False

RED     = "\033[91m"
YELLOW  = "\033[93m"
WHITE   = "\033[97m"
GREEN   = "\033[92m"
BLUE    = "\033[94m"
PLUM    = "\033[95m"
RESET   = "\033[0m"
characters = [
    Character("Miss Scarlett", f"{RED}R{RESET}", (24, 7)),
    Character("Colonel Mustard", f"{YELLOW}Y{RESET}", (17, 0)),
    Character("Mrs. White", f"{WHITE}W{RESET}", (0, 9)),
    Character("Reverend Green", f"{GREEN}G{RESET}", (0, 14)),
    Character("Mrs. Peacock", f"{BLUE}B{RESET}", (6, 23)),
    Character("Professor Plum", f"{PLUM}P{RESET}", (19, 23))
]

# Weapon definition
class Weapon:
    def __init__(self, name):
        self.name = name
        self.room = None
weapons = [
    Weapon("Candlestick"),
    Weapon("Dagger"),
    Weapon("Lead Pipe"),
    Weapon("Revolver"),
    Weapon("Rope"),
    Weapon("Wrench")
]

DIRECTIONS = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1),
}

player_number = 0
num_players = 0
game_over = False
solution_character = ""
solution_weapon = ""
solution_room = ""

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def show_board():
    board_display = []
    info_str = "[.] square   D door\nTokens: S Scarlett, M Mustard, W White, G Green, C Peacock, P Plum"
    for row in range(HEIGHT):
        board_display_row = ""
        for column in range(WIDTH):
            tile = BOARD_LAYOUT[row][column]
            if tile == 0: #empty
                cell = "   "
            elif tile == 1: #square
                cell = "[.]"
            elif tile == 2: #door
                cell = " D "
            elif tile == 3: #wall
                up = row > 0 and BOARD_LAYOUT[row - 1][column] == 3
                down = row < HEIGHT - 1 and BOARD_LAYOUT[row + 1][column] == 3
                left = column > 0 and BOARD_LAYOUT[row][column - 1] == 3
                right = column < WIDTH - 1 and BOARD_LAYOUT[row][column + 1] == 3
            
                horizontal = left or right
                vertical = up or down
                if horizontal and vertical:
                    cell = " + "
                elif horizontal:
                    cell = "---"
                elif vertical:
                    cell = " | "
                else:
                    cell = " + "
            board_display_row += cell
        board_display.append(list(board_display_row))

    for room in ROOMS:
        row, col = room.name_position
        board_display[row][col*3:col*3+len(room.name)] = list(room.name)
    for character in characters:
        if character.location == None:
            continue
        row, col = character.location
        if BOARD_LAYOUT[row][col] != 2:
            board_display[row][col*3+1] = character.color
        else:
            for door in DOORS:
                if door.position == (row, col):
                    info_str += "\n" + character.name + " in " + door.room
    for weapon in weapons:
        if weapon.room != None:
            info_str += "\n" + weapon.name + " in " + weapon.room
    
    print("\nCluedo Board (25x24)")
    for row in board_display:
        print("".join(row))
    print(info_str)

def choose_card(cards):
    for i in range(len(cards)):
        print(str(i) + ": " + cards[i].name)
    while True:
        chosen = input("Choose a number: ")
        if chosen.isdigit():
            chosen = int(chosen)
            if chosen >= 0 and chosen < len(cards):
                return chosen
        print("Invalid card number.")

def get_room_exit_options(room_name, player_name):
    exits_by_direction = {}
    for door in DOORS:
        if door.room != room_name:
            continue
        exit_row = door.position[0] + DIRECTIONS[door.direction][0]
        exit_col = door.position[1] + DIRECTIONS[door.direction][1]
        exit_position = (exit_row, exit_col)

        invalid = False
        for other_player in characters:
            if other_player.name != player_name and other_player.location == exit_position:
                invalid = True
                break

        if not invalid:
            # Some rooms have multiple (list) doors facing the same direction
            if door.direction not in exits_by_direction:
                exits_by_direction[door.direction] = []
            exits_by_direction[door.direction].append(exit_position)

    options = {}
    for direction in exits_by_direction:
        exits = exits_by_direction[direction]
        if len(exits) == 1:
            options[direction] = exits[0]
        else:
            for number in range(len(exits)):
                label = direction + " " + str(number)
                options[label] = exits[number]
    return options


def make_accusation():
    global game_over
    player = characters[player_number]
    # Prompt for accusation
    print("Choose a character:")
    accused_character = characters[choose_card(characters)].name
    print("Choose a weapon:")
    accused_weapon = weapons[choose_card(weapons)].name
    print("Choose a room:")
    accused_room = ROOMS[choose_card(ROOMS)].name
    print(f"{player.name} accuses {accused_character} with the {accused_weapon} in the {accused_room}.")
    # Check accusation
    if accused_character == solution_character and accused_weapon == solution_weapon and accused_room == solution_room:
        print("Correct accusation! " + player.name + " wins!")
        game_over = True
        return
    # If a player makes an incorrect accusation, they lose but must still answer/refute suggestions
    print(f"Incorrect accusation. {player.name} loses their future turns, but may still refute.")
    player.lose = True
    player.location = None
    player.room = None
    # Check if all players lost(draw)
    active_players_left = 0
    for active_player in characters[:num_players]:
        if not active_player.lose:
            active_players_left += 1
    if active_players_left == 0:
        print("No players remain. The game is a draw.")
        game_over = True

def make_suggestion():
    global player_number, num_players
    player_name = characters[player_number].name
    player_room = characters[player_number].room
    # Prompt for suggestion
    print(f"{player_name} make a suggestion for the {player_room}.")
    print("Choose a character:")
    character_num = choose_card(characters)
    print("Choose a weapon:")
    weapon_num = choose_card(weapons)
    chosen_character = characters[character_num].name
    chosen_weapon = weapons[weapon_num].name
    # Move suggested character and weapon into the room
    characters[character_num].location = characters[player_number].location
    characters[character_num].room = player_room
    weapons[weapon_num].room = player_room
    print(f"{player_name} suggested {chosen_character} with the {chosen_weapon} in the {player_room}")
    # Other players must refute the suggestion if possible
    refuted = False
    for i in range(1, num_players):
        other_player = characters[(player_number + i) % num_players]
        matching_cards = []
        for card in other_player.cards:
            if card in [chosen_character, chosen_weapon, player_room]:
                matching_cards.append(card)
        if len(matching_cards) > 0:
            refuted = True
            print(f"{other_player.name} can refute the suggestion.")
            if len(matching_cards) == 1:
                shown_card = matching_cards[0]
                print(f"{other_player.name} showed {shown_card} to {player_name}")
            # If the other player has multiple cards that refute the suggestion, they can choose which one to show
            else:
                print(f"{other_player.name}, choose one card to show only to the suggester: ")
                for i in range(len(matching_cards)):
                    print(str(i) + ": " + matching_cards[i])
                while True:
                    chosen = input("Choose a number: ")
                    if chosen.isdigit():
                        chosen = int(chosen)
                        if chosen >= 0 and chosen < len(matching_cards):
                            shown_card =  matching_cards[chosen]
                            print(f"{other_player.name} showed {shown_card} to {player_name}")
                            break
                    print("Invalid card number.")
            break
    if not refuted:
        print("No one could refute that suggestion.")
    while True:
        answer = input(f"{player_name}, make an accusation (y/n)?: ")
        if answer == "y":
            make_accusation()
            input("Press enter to continue.")
            return
        if answer == "n":
            return
        print("Please enter a y or n.")

def player_turn():
    global player_number, num_players
    clear_screen()
    show_board()
    player_name = characters[player_number].name
    player_location = characters[player_number].location
    player_room = characters[player_number].room
    while True:
        actions = ["clear", "show board", "show hand", "roll"]
        if player_room:
            actions.append("suggest")
            if player_room in SECRET_PASSAGES:
                actions.append("secret passage")
        while True:
            action_text = ", ".join(actions)
            action = input(f"{player_name}'s turn, choose an action({action_text}): ").lower()
            if action in actions:
                break
            print("Invalid action.")
        if action == "clear":
            clear_screen()
        if action == "show board":
            show_board()
        if action == "show hand":
            card_text = ", ".join(characters[player_number].cards)
            print(f"{player_name}'s (secret) cards: {card_text}")
        # Dice roll
        if action == "roll":
            roll = random.randint(1, 6)
            print(f"You rolled {str(roll)}.")
            moved = 0
            # Movement
            while moved < roll:
                # Get valid moves
                options = {}
                if player_room:
                    options = get_room_exit_options(player_room, player_name)
                else:
                    for direction in DIRECTIONS:
                        new_row = player_location[0] + DIRECTIONS[direction][0]
                        new_col = player_location[1] + DIRECTIONS[direction][1]
                        if new_row < 0 or new_row >= HEIGHT:
                            continue
                        if new_col < 0 or new_col >= WIDTH:
                            continue
                        tile = BOARD_LAYOUT[new_row][new_col]
                        if tile == 1 or tile == 2: # Only moves to squares/doors are valid
                            invalid = False
                            # If moving to a square, check if another player is already there
                            if tile == 1:
                                for other_player in characters:
                                    if other_player.name != player_name and other_player.location == (new_row, new_col):
                                        invalid = True
                                        break
                            if not invalid:
                                options[direction] = (new_row, new_col)
                # Choose valid move
                if len(options) == 0:
                    print("There are no valid spaces to move to.")
                    input("Press enter to continue.")
                    break

                choices_text = ", ".join(options)
                print(f"Choices: {choices_text}")
                direction = input("Move one space: ").lower()
                if direction not in options:
                    print("Invalid move.")
                    continue
                # Movement
                characters[player_number].location = options[direction]
                player_location = characters[player_number].location
                moved = moved + 1
                clear_screen()
                show_board()
                # Entering/exiting rooms
                characters[player_number].room = None
                player_room = None
                for door in DOORS:
                    if player_location == door.position:
                        characters[player_number].room = door.room
                        print(f"{player_name} entered the {door.room}.")
                        make_suggestion()
                        return
            print(f"Movement ended at {str(characters[player_number].location)}")
            break
        elif action == "suggest" and action in actions:
            make_suggestion()
            break
        elif action == "secret passage" and action in actions:
            for door in DOORS:
                if SECRET_PASSAGES[player_room] == door.room:
                    characters[player_number].location = door.position
            characters[player_number].room = SECRET_PASSAGES[player_room]
            make_suggestion()
            break
    print("\n" + "_" * 50)

def main():
    global player_number, num_players, solution_character, solution_weapon, solution_room, game_over
    game_over = False
    deck = []
    for character in characters:
        deck.append(character.name)
    for weapon in weapons:
        deck.append(weapon.name)
    for room in ROOMS:
        deck.append(room.name)
    solution_character = random.choice(characters).name
    solution_weapon = random.choice(weapons).name
    solution_room = random.choice(ROOMS).name
    deck.remove(solution_character)
    deck.remove(solution_weapon)
    deck.remove(solution_room)
    random.shuffle(deck)

    while True:
        input_str = input("How many players: ")
        if input_str.isdigit():
            num_players = int(input_str)
            if num_players>=2 and num_players<=6:
                break
        print("Please enter a number between 2 and 6")
    if num_players < 6:
        for character in characters[num_players:]:
            character.location = None
    for number in range(len(deck)):
        player_num = number % num_players
        characters[player_num].cards.append(deck[number])
    while not game_over:
        player_turn()
        if game_over:
            break
        player_number = (player_number + 1) % num_players
        while characters[player_number].lose:
            player_number = (player_number + 1) % num_players
if __name__ == "__main__":
    main()