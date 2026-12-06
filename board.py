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
    def __init__(self, position: tuple, direction: str, room: str):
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
    def __init__(self, name: str, name_position: tuple, doors: list):
        self.name = name
        self.name_position = name_position
        self.doors = doors
ROOMS = [
    Room("Kitchen", (3, 1), [3]),
    Room("Conservatory", (2, 19), [0]),
    Room("Ballroom", (4, 10), [1, 2, 4, 5]),
    Room("Billiard Room", (10, 19), [6, 8]),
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

TOTAL_PLAYERS = 6
RED     = "\033[91m"
YELLOW  = "\033[93m"
WHITE   = "\033[97m"
GREEN   = "\033[92m"
BLUE    = "\033[94m"
PLUM    = "\033[95m"
RESET   = "\033[0m"

# Character definition(can be human or ai)
class Character:
    def __init__(self, name: str, color: str, location: tuple):
        self.name = name
        self.color = color
        self.location = location
        self.cards = []
        self.room = None
        self.lose = False
        self.ai = None
        self.infoTracking = None # For human players
        self.clue_sheet_ai_helper = None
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
    def __init__(self, name: str):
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

def get_room_exit_options(room_name: str, player_name: str):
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
    for direction, exits in exits_by_direction.items():
        if len(exits) == 1:
            options[direction] = exits[0]
        else:
            for number in range(len(exits)):
                label = direction + " " + str(number)
                options[label] = exits[number]
    return options

def get_valid_move_options(player: Character):
    options = {}
    if player.room:
        return get_room_exit_options(player.room, player.name)
    for direction, (row_change, col_change) in DIRECTIONS.items():
        new_row = player.location[0] + row_change
        new_col = player.location[1] + col_change
        if new_row < 0 or new_row >= HEIGHT or new_col < 0 or new_col >= WIDTH:
            continue
        tile = BOARD_LAYOUT[new_row][new_col]
        # Only moves to squares/doors are valid
        valid = True
        if tile not in [1, 2]:
            valid = False
        # If moving to a square, check if another player is already there
        if tile == 1:
            for other_player in characters:
                if other_player.name != player.name and other_player.location == (new_row, new_col):
                    valid = False
        if valid:
            options[direction] = (new_row, new_col)
    return options