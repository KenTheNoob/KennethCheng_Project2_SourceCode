import random
import os
# Mansion Layout
# 0 = empty, 1 = square, 2 = door, 3 = wall, 4 = room name display position
HEIGHT = 25
WIDTH = 24
BOARD_LAYOUT = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [3, 3, 3, 3, 3, 3, 0, 1, 1, 1, 3, 3, 3, 3, 1, 1, 1, 0, 3, 3, 3, 3, 3, 3],
    [3, 0, 0, 0, 0, 3, 1, 1, 3, 3, 3, 0, 0, 3, 3, 3, 1, 1, 3, 4, 0, 0, 0, 3],
    [3, 4, 0, 0, 0, 3, 1, 1, 3, 0, 0, 0, 0, 0, 0, 3, 1, 1, 3, 0, 0, 0, 0, 3],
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
    Room("Conservatory", (2, 19), [0]),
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

# Character definition(can be human or ai)
class Character:
    def __init__(self, name, color, location):
        self.name = name
        self.color = color
        self.location = location
        self.cards = []
        self.room = None
        self.lose = False
        self.ai = None
        self.infoTracking = None # For human players

TOTAL_PLAYERS = 6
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

ALL_CARDS = []
for character in characters:
    ALL_CARDS.append(character.name)
for weapon in weapons:
    ALL_CARDS.append(weapon.name)
for room in ROOMS:
    ALL_CARDS.append(room.name)

class Knowledge:
    def __init__(self, initial_cards):
        self.remaining_cards = set()
        for card in ALL_CARDS:
            self.remaining_cards.add(card)
        self.eliminated_cards = set()
        for card in initial_cards:
            self.eliminate_card(card)
        self.clue_sheet = {}
        for card in ALL_CARDS:
            self.clue_sheet[card] = {character.name : "" for character in characters}
    def eliminate_card(self, card):
        self.eliminated_cards.add(card)
        self.remaining_cards.discard(card)
    def show_clue_sheet(self):
        print("CLUES")
        print(f"{'Card':20}|", end="")
        for character in ["Scarlet", "Mustard", "White", "Green", "Peacock", "Plum"]:
            print(f"{character:10}|", end="")
        print()
        for card in ALL_CARDS:
            print(f"{card:20}|", end='')
            for character in characters:
                print(f"{self.clue_sheet[card][character.name]:10}|", end='')
            print()
    def adjust_clue_sheet(self):
        print("Choosing card/row")
        choice = choose_card(["character", "weapon", "location"])
        if choice == 0:
            card = characters[choose_card(characters)].name
        elif choice == 1:
            card = weapons[choose_card(weapons)].name
        elif choice == 2:
            card = ROOMS[choose_card(ROOMS)].name
        print("Choosing player/column")
        cell = characters[choose_card(characters)].name
        while True:
            mark = input("Type a mark: ")
            if len(mark) <= 6:
                break
            print("Mark is too long(maximum length 6)")
        self.clue_sheet[card][cell] = mark


class Agent:
    def __init__(self, player_index, initial_knowledge):
        self.player_index = player_index
        self.knowledge = initial_knowledge
        self.target_room = None
        self.solution = None
    def observe_suggestion(self, suggester, suggested_cards, refuter, shown_card, players_checked):
        pass
    def infer(self):
        pass
    def choose_move(self, options):
        return random.choice(list(options))
    def choose_suggestion(self):
        return (random.choice(characters).name, random.choice(weapons).name)

player_number = 0
human_players = 0
game_over = False
solution_character = ""
solution_weapon = ""
solution_room = ""

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def show_board():
    board_display = []
    info_str = "[.] square   D door\nTokens: R Scarlett, Y Mustard, W White, G Green, B Peacock, P Plum"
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
        row, col = character.location
        if BOARD_LAYOUT[row][col] != 2:
            board_display[row][col*3+1] = character.color
        else:
            for door in DOORS:
                if door.position == (row, col):
                    for room in ROOMS:
                        if room.name == door.room:
                            row, col = room.name_position
                            row += 1
                            offset = 0
                            char = board_display[row][col*3]
                            while char != " ":
                                offset += 1
                                char = board_display[row][col*3+offset]
                            board_display[row][col*3+offset] = character.color
    for weapon in weapons:
        if weapon.room != None:
            info_str += "\n" + weapon.name + " in " + weapon.room
    
    print("\nCluedo Board (25x24)")
    for row in board_display:
        print("".join(row))
    print(info_str)

def show_information_tracking(player):
    info = player.infoTracking
    print(f"{player.name}'s information tracking (other players look away):")
    print("Eliminated cards: " + (", ".join(sorted(info.eliminated_cards)) or "none"))
    print("Remaining possible cards: " + (", ".join(sorted(info.remaining_cards)) or "none"))
    info.show_clue_sheet()

def choose_card(cards):
    for i in range(len(cards)):
        if hasattr(cards[i], "name"):
            card_name = cards[i].name
        else:
            card_name = cards[i]
        print(str(i) + ": " + card_name)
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


def make_accusation(player):
    global game_over
    if player.ai:
        solution = player.ai.solution
        if solution is None:
            return
        accused_character, accused_weapon, accused_room = solution
    else:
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
    # Check if all players lost(draw)
    active_players_left = 0
    for active_player in characters[:TOTAL_PLAYERS]:
        if not active_player.lose:
            active_players_left += 1
    if active_players_left == 0:
        print("No players remain. The game is a draw.")
        game_over = True

def make_suggestion(player):
    print(f"{player.name}, please make a suggestion for the {player.room}.")
    if player.ai:
        player.ai.last_suggested_room = player.room
        chosen_character, chosen_weapon = player.ai.choose_suggestion()
    else:
        print("Choose a character:")
        character_num = choose_card(characters)
        print("Choose a weapon:")
        weapon_num = choose_card(weapons)
        chosen_character = characters[character_num].name
        chosen_weapon = weapons[weapon_num].name
    # Move suggested character and weapon into the room
    for character in characters:
        if character.name == chosen_character:
            suggested_player = character
            break
    for weapon in weapons:
        if weapon.name == chosen_weapon:
            suggested_weapon = weapon
            break
    suggested_player.location = player.location
    suggested_player.room = player.room
    suggested_weapon.room = player.room
    print(f"{player.name} suggested {chosen_character} with the {chosen_weapon} in the {player.room}")
    # Other players must refute the suggestion if possible
    refuted = False
    refuter_index = None
    shown_card = None
    players_checked = []
    # For each refuter check if they have matching cards
    for offset in range(1, TOTAL_PLAYERS):
        other_player_index = (player_number + offset) % TOTAL_PLAYERS
        other_player = characters[other_player_index]
        matching_cards = []
        for card in other_player.cards:
            if card in [chosen_character, chosen_weapon, player.room]:
                matching_cards.append(card)
        # Choose the card to show
        if len(matching_cards) > 0:
            refuted = True
            refuter_index = other_player_index
            print(f"{other_player.name} refuted the suggestion.")
            if other_player.ai:
                shown_card = random.choice(matching_cards)
            elif len(matching_cards) == 1:
                shown_card = matching_cards[0]
            # If the other player has multiple cards that refute the suggestion, they can choose which one to show
            elif len(matching_cards) > 1:
                input(f"Other players, look away. Press Enter for {other_player.name} to choose a card.")
                print(f"{other_player.name}, choose one card to show only to the suggester: ")
                for i in range(len(matching_cards)):
                    print(str(i) + ": " + matching_cards[i])
                while True:
                    chosen = input("Choose a number: ")
                    if chosen.isdigit():
                        chosen = int(chosen)
                        if chosen >= 0 and chosen < len(matching_cards):
                            shown_card = matching_cards[chosen]
                            break
                    print("Invalid card number.")
            break
        players_checked.append(other_player_index)
    # Show the card
    if refuted:
        if not player.ai:
            input(f"Other players, look away. Press Enter for {player.name} to view the card.")
            print(f"{other_player.name} showed {shown_card} to {player.name}")
            input("Press Enter to hide the card.")
            player.infoTracking.eliminate_card(shown_card)
            clear_screen()
        else:
            input("Press Enter to continue")
    else:
        print("No one could refute that suggestion.")
    # Allow making an accusation after a suggestion
    if player.ai:
        if player.ai.solution:
            make_accusation(player)
    else:
        while True:
            answer = input(f"{player.name}, make an accusation (y/n)?: ").lower()
            if answer == "y":
                make_accusation(player)
                input("Press enter to continue.")
                return
            if answer == "n":
                return
            print("Please enter a y or n.")

def choose_action(player, actions):
    if player.ai:
        if player.ai.solution:
            return "accuse"
        if "suggest" in actions:
            # Make a suggestion in a room, then move towrads the next room
            if player.room == player.ai.target_room:
                return "suggest"
            if "secret passage" in actions:
                passage_room = SECRET_PASSAGES[player.room]
                if passage_room == player.ai.target_room:
                    return "secret passage"
        return "roll"
    while True:
        action_text = ", ".join(actions)
        action = input(f"{player.name}'s turn, choose an action({action_text}): ").lower()
        if action in actions:
            return action
        print("Invalid action.")

def choose_move(player, options):
    if player.ai:
        return player.ai.choose_move(options)
    action_text = ", ".join(options)
    print(f"Choices: {action_text}")
    while True:
        direction = input("Move one space: ").lower()
        if direction in options:
            return direction
        print("Invalid action.")

def player_turn(player):
    global player_number
    clear_screen()
    show_board()
    while True:
        actions = ["clear", "show board", "show hand", "show clues", "adjust clues", "roll", "accuse"]
        if player.room:
            actions.append("suggest")
            if player.room in SECRET_PASSAGES:
                actions.append("secret passage")
        action = choose_action(player, actions)
        if action == "clear":
            clear_screen()
        if action == "show board":
            clear_screen()
            show_board()
        if action == "show hand":
            clear_screen()
            card_text = ", ".join(characters[player_number].cards)
            print(f"{player.name}'s (secret) cards: {card_text}")
        if action == "show clues":
            clear_screen()
            show_information_tracking(player)
        if action == "adjust clues":
            clear_screen()
            player.infoTracking.adjust_clue_sheet()
        if action == "accuse":
            make_accusation(player)
            break
        # Dice roll
        if action == "roll":
            clear_screen()
            show_board()
            roll = random.randint(1, 6)
            print(f"You rolled {str(roll)}.")
            moved = 0
            # Movement
            while moved < roll:
                # Get valid moves
                options = {}
                if player.room:
                    options = get_room_exit_options(player.room, player.name)
                else:
                    for direction in DIRECTIONS:
                        new_row = player.location[0] + DIRECTIONS[direction][0]
                        new_col = player.location[1] + DIRECTIONS[direction][1]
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
                                    if other_player.name != player.name and other_player.location == (new_row, new_col):
                                        invalid = True
                                        break
                            if not invalid:
                                options[direction] = (new_row, new_col)
                # Choose valid move
                if len(options) == 0:
                    print("There are no valid spaces to move to.")
                    if not player.ai:
                        input("Press enter to continue.")
                    break
                direction = choose_move(player, options)
                # Movement
                characters[player_number].location = options[direction]
                player_location = characters[player_number].location
                moved = moved + 1
                clear_screen()
                show_board()
                # Entering/exiting rooms
                player.room = None
                for door in DOORS:
                    if player_location == door.position:
                        player.room = door.room
                        print(f"{player.name} entered the {door.room}.")
                        make_suggestion(player)
                        return
            break
        elif action == "suggest" and action in actions:
            make_suggestion(player)
            break
        elif action == "secret passage" and action in actions:
            for door in DOORS:
                if SECRET_PASSAGES[player.room] == door.room:
                    characters[player_number].location = door.position
            characters[player_number].room = SECRET_PASSAGES[player.room]
            make_suggestion(player)
            break
    print("\n" + "_" * 50)

def main():
    global player_number, human_players, solution_character, solution_weapon, solution_room, game_over
    game_over = False
    deck = ALL_CARDS.copy()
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
            human_players = int(input_str)
            if human_players >= 1 and human_players <= TOTAL_PLAYERS:
                break
        print("Please enter a number between 1 and 6")
    for number in range(len(deck)):
        player_num = number % TOTAL_PLAYERS
        characters[player_num].cards.append(deck[number])
    for index, character in enumerate(characters):
        character.infoTracking = Knowledge(character.cards)
        if index >= human_players:
            characters[index].ai = Agent(index, Knowledge(character.cards))
    while not game_over:
        player_turn(characters[player_number])
        if game_over:
            break
        player_number = (player_number + 1) % TOTAL_PLAYERS
        while characters[player_number].lose:
            player_number = (player_number + 1) % TOTAL_PLAYERS
if __name__ == "__main__":
    main()