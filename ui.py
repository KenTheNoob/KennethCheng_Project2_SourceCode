import os
from board import HEIGHT, WIDTH, BOARD_LAYOUT, ROOMS, DOORS, ALL_CARDS, Character, characters, weapons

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

def show_information_tracking(player: Character):
    info = player.infoTracking
    print(f"{player.name}'s information tracking (other players look away):")
    print("Eliminated solution cards: " + (", ".join(sorted(info.eliminated_cards)) or "none"))
    print("Possible solution cards: " + (", ".join(sorted(info.remaining_cards)) or "none"))
    print("CLUES")
    print(f"{'Card':20}|", end="")
    for character in ["Scarlet", "Mustard", "White", "Green", "Peacock", "Plum", "Case"]:
        print(f"{character:10}|", end="")
    print()
    for card in ALL_CARDS:
        print(f"{card:20}|", end="")
        for character in characters:
            print(f"{info.clue_sheet[card][character.name]:10}|", end="")
        print(f"{info.clue_sheet[card]["Case"]:10}|")

def choose_card(cards: list):
    for index, card in enumerate(cards):
        card_name = card.name if hasattr(card, "name") else card
        print(f"{index}: {card_name}")
    while True:
        chosen = input("Choose a number: ")
        if chosen.isdigit():
            chosen = int(chosen)
            if 0 <= chosen < len(cards):
                return chosen
        print("Invalid card number.")