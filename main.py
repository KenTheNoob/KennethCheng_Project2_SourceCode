import random
from board import ALL_CARDS, DOORS, ROOMS, SECRET_PASSAGES, TOTAL_PLAYERS, Character, characters, weapons, get_valid_move_options
from ui import clear_screen, show_board, show_information_tracking, choose_card
from ai import Agent
from knowledge import Knowledge

player_number = 0
human_players = 0
game_over = False
solution_character = ""
solution_weapon = ""
solution_room = ""
suggestions = 0

def make_accusation(player: Character):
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
        input("Press Enter to continue")
        game_over = True
        return
    # If a player makes an incorrect accusation, they lose but must still answer/refute suggestions
    print(f"Incorrect accusation. {player.name} loses their future turns, but may still refute.")
    input("Press Enter to continue")
    player.lose = True
    # Check if all players lost(draw)
    active_players_left = 0
    for active_player in characters[:TOTAL_PLAYERS]:
        if not active_player.lose:
            active_players_left += 1
    if active_players_left == 0:
        print("No players remain. The game is a draw.")
        game_over = True

def make_suggestion(player: Character):
    global suggestions
    suggestions += 1
    print(f"{player.name}, please make a suggestion for the {player.room}.")
    if player.ai:
        suggested_character, suggested_weapon = player.ai.make_suggestion()
    else:
        print("Choose a character:")
        suggested_character = characters[choose_card(characters)]
        print("Choose a weapon:")
        suggested_weapon = weapons[choose_card(weapons)]
    # Move suggested character and weapon into the room
    suggested_character.location = player.location
    suggested_character.room = player.room
    suggested_weapon.room = player.room
    print(f"{player.name} suggested {suggested_character.name} with the {suggested_weapon.name} in the {player.room}")
    # Other players must refute the suggestion if possible
    refuter = None
    non_refuters = [] # Record players who could not refute the suggestion for inference
    shown_card = None
    # For each refuter check if they have matching cards
    for offset in range(1, TOTAL_PLAYERS):
        other_player_index = (player_number + offset) % TOTAL_PLAYERS
        other_player = characters[other_player_index]
        matching_cards = []
        for card in other_player.cards:
            if card in [suggested_character.name, suggested_weapon.name, player.room]:
                matching_cards.append(card)
        # Choose the card to show
        if len(matching_cards) > 0:
            refuter = other_player # If a player can refute, refuter is no longer None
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
        # Record players who could not refute the suggestion
        non_refuters.append(other_player)
    # Each AI observes the suggestion and adds it to their knowledge base
    for character in characters:
        # If the AI is the suggester, it is shown the card directly
        card_shown_to_ai = None
        if character.name == player.name:
            card_shown_to_ai = shown_card
        suggested_cards = [suggested_character.name, suggested_weapon.name, player.room]
        if character.ai:
            character.ai.observe_suggestion(player.name, suggested_cards, refuter.name if refuter else None, card_shown_to_ai, non_refuters)
        else:
            character.clue_sheet_ai_helper.observe_suggestion(player.name, suggested_cards, refuter.name if refuter else None, card_shown_to_ai, non_refuters)

    # Show the card
    if refuter is not None:
        if not player.ai:
            input(f"Other players, look away. Press Enter for {player.name} to view the card.")
            print(f"{other_player.name} showed {shown_card} to {player.name}")
            input("Press Enter to hide the card.")
            player.infoTracking.eliminate_card(shown_card)
            clear_screen()
        else:
            # Pause before clearing screen so player can see AI suggestion and refutation
            input("Press Enter to continue") # You can comment this out to test AI agents more quickly
            pass
    else:
        print("No one could refute that suggestion.")
    # Allow making an accusation after a suggestion
    if player.ai:
        if player.ai.solution:
            make_accusation(player)
    else:
        while True:
            answer = "n"
            answer = input(f"{player.name}, make an accusation (y/n)?: ").lower()
            if answer == "y":
                make_accusation(player)
                input("Press Enter to continue.")
                return
            if answer == "n":
                return
            print("Please enter a y or n.")

def choose_action(player: Character, actions: list):
    if player.ai:
        if player.ai.solution:
            return "accuse"
        if "suggest" in actions:
            # Make a suggestion in a room, then move towrads the next room
            if player.room == player.ai.target_room or player.ai.target_room is None:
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

def choose_move(player: Character, options: dict):
    if player.ai:
        return player.ai.choose_move(options)
    action_text = ", ".join(options)
    print(f"Choices: {action_text}")
    while True:
        direction = input("Move one space: ").lower()
        if direction in options:
            return direction
        print("Invalid action.")

def player_turn(player: Character):
    global player_number
    clear_screen()
    show_board()
    while True:
        actions = ["clear", "show board", "show hand", "show clues", "adjust clues", "ai clue help", "roll", "accuse"]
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
        if action == "ai clue help":
            clear_screen()
            player.infoTracking.adjust_clue_sheet_with_ai()
        if action == "accuse":
            make_accusation(player)
            break
        # Dice roll
        if action == "roll":
            clear_screen()
            show_board()
            roll = random.randint(1, 6)
            print(f"{player.name} rolled {str(roll)}.")
            moved = 0
            # Movement
            while moved < roll:
                options = get_valid_move_options(player)
                # Choose valid move
                if len(options) == 0:
                    print("There are no valid spaces to move to.")
                    if not player.ai:
                        input("Press Enter to continue.")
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
    global player_number, human_players, solution_character, solution_weapon, solution_room, game_over, suggestions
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
        character.infoTracking = Knowledge(character.name, character.cards)
        character.clue_sheet_ai_helper = Agent(index)
        if index >= human_players:
            characters[index].ai = Agent(index)
    total_turns = 0
    while not game_over:
        player_turn(characters[player_number])
        total_turns += 1
        if game_over:
            print(f"Turns: {total_turns}\tSuggestions: {suggestions}")
            input("Press Enter to exit the game")
            break
        player_number = (player_number + 1) % TOTAL_PLAYERS
        while characters[player_number].lose:
            player_number = (player_number + 1) % TOTAL_PLAYERS
if __name__ == "__main__":
    main()