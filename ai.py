import random
from board import DOORS, ROOMS, ALL_CARDS, characters, weapons, get_valid_move_options
from collections import deque
from copy import copy

class Agent:
    def __init__(self, player_index: int):
        self.player_index = player_index
        self.known_solution_cards = set()
        self.eliminated_solution_cards = set()
        self.known_player_cards = {player.name: set() for player in characters}
        self.eliminated_player_cards = {player.name: set() for player in characters}
        self.observations = [] # constraints
        self.target_room = None
        self.target_door = None
        self.solution = None
        # Add initial cards
        player = characters[self.player_index]
        for card in player.cards:
            self.known_player_cards[player.name].add(card)
        self.infer()
    def observe_suggestion(self, suggester: str, suggested_cards: list, refuter: str | None, shown_card: str | None, non_refuters: list):
        # suggester: str is not used. Makes sense as long as we keep track of non-refuters
        # All non-refuters cannot have the suggested cards
        for non_refuter in non_refuters:
            self.eliminated_player_cards[non_refuter.name].update(suggested_cards)
        if refuter is not None:
            # A refuter must have one of the three suggested cards
            self.observations.append((refuter, set(suggested_cards)))
            # If a card is shown, the suggester knows the refuter has that card
            if shown_card is not None:
                self.known_player_cards[refuter].add(shown_card)
        self.infer()
    # Reused helper function
    def get_possible_card_owners(self, card: str):
        possible_card_owners = set()
        # Get all players who have not eliminated the card
        for owner in characters:
            if card not in self.eliminated_player_cards[owner.name]:
                possible_card_owners.add(owner.name)
        # Also check if the case file eliminated the card
        if card not in self.eliminated_solution_cards:
            possible_card_owners.add("Case")
        return possible_card_owners
    def infer(self):
        changed = True
        while changed:
            changed = False
            for refuter, suggested_cards in self.observations: # Observations are the constraints
                # If the refuted card is known, the constraint can be discarded/ignored
                if self.known_player_cards[refuter].intersection(suggested_cards):
                    continue
                # The refuter must have one of the three suggested cards
                # If two of suggested cards are eliminated, the refuter must have the third suggested card
                possible_cards = suggested_cards.difference(self.eliminated_player_cards[refuter])
                if len(possible_cards) == 1:
                    card = possible_cards.pop()
                    if card not in self.known_player_cards[refuter]: # Check if the set will change when adding the card
                        self.known_player_cards[refuter].add(card)
                        changed = True
            # There is only one of each card
            # If a player's card is known, no other players have that card and it is not in the case file
            # If the card is in the case file, no players have that card
            for player in characters:
                for other_player in characters:
                    if other_player.name != player.name:
                        # If the player has known cards not eliminated for other players
                        difference = self.known_player_cards[player.name].difference(self.eliminated_player_cards[other_player.name])
                        if len(difference):
                            self.eliminated_player_cards[other_player.name].update(difference)
                            changed = True
                # If the player has known cards not eliminated for the case file
                difference = self.known_player_cards[player.name].difference(self.eliminated_solution_cards)
                if len(difference):
                    self.eliminated_solution_cards.update(difference)
                    changed = True
            # If the case file has known cards not eliminated for other players
            for card in self.known_solution_cards:
                for player in characters:
                    difference = {card}.difference(self.eliminated_player_cards[player.name])
                    if len(difference):
                        self.eliminated_player_cards[player.name].update(difference)
                        changed = True
                card_type = self.get_card_type(card)
                for other_card in self.get_cards_of_type(card_type):
                    if other_card != card and other_card not in self.eliminated_solution_cards:
                        self.eliminated_solution_cards.add(other_card)
                        changed = True
            # Every player has exactly 3 cards in a 6 player game
            # If we know all (3) cards in a player's hand, they cannot have any other cards
            # This also applies if the solution has 3 known cards, but by then, the game is solved, so skip
            for player in characters:
                if len(self.known_player_cards[player.name]) == 3:
                    cards_to_eliminate = set(ALL_CARDS).difference(self.known_player_cards[player.name])
                    if not cards_to_eliminate.issubset(self.eliminated_player_cards[player.name]):
                        self.eliminated_player_cards[player.name].update(cards_to_eliminate)
                        changed = True
            # All cards must be owned by a player or be in the case file
            # If all but one player+case file have a card eliminated, the remaining player/case file must have the card
            for card in ALL_CARDS:
                possible_card_owners = self.get_possible_card_owners(card)
                # Infer card location
                if len(possible_card_owners) == 1:
                    owner = possible_card_owners.pop()
                    if owner != "Case":
                        if card not in self.known_player_cards[owner]:
                            self.known_player_cards[owner].add(card)
                            self.eliminated_solution_cards.add(card)
                            changed = True
                    elif card not in self.known_solution_cards:
                        self.known_solution_cards.add(card)
                        changed = True
            # If there are n unelimated cards of a player, and their hand has n cards, those cards are known
            for player in characters:
                uneliminated_cards = set(ALL_CARDS).difference(self.eliminated_player_cards[player.name])
                if len(uneliminated_cards) == 3: # 3 cards remaining
                    for uneliminated_card in uneliminated_cards: # Check if set changes
                        if uneliminated_card not in self.known_player_cards[player.name]:
                            self.known_player_cards[player.name].add(uneliminated_card)
                            changed = True
            # Above also applies to the case file
            uneliminated_cards = set(ALL_CARDS).difference(self.eliminated_solution_cards)
            uneliminated_types = {self.get_card_type(card) for card in uneliminated_cards}
            if len(uneliminated_cards) == 3 and len(uneliminated_types) == 3:
                for uneliminated_card in uneliminated_cards:
                    if uneliminated_card not in self.known_solution_cards:
                        self.known_solution_cards.add(uneliminated_card)
                        changed = True
            # The case file must have a card of each type
            # If all but one cards of a type have are known, then the case file must have the remaining card
            # Known character cards are eliminated in case file by inference above so use that to calculate
            for card_type in (characters, weapons, ROOMS):
                remaining = []
                for card in card_type:
                    if card.name not in self.eliminated_solution_cards:
                        remaining.append(card.name)
                if len(remaining) == 1:
                    for card in remaining:
                        if card not in self.known_solution_cards:
                            self.known_solution_cards.add(card)
                            changed = True
        # Check if the solution is solved
        solution_cards = []
        for card_type in (characters, weapons, ROOMS):
            matching_cards = []
            for card in card_type:
                if card.name in self.known_solution_cards:
                    matching_cards.append(card.name)
            if len(matching_cards) != 1:
                solution_cards = []
                break
            solution_cards.append(matching_cards[0])
        if len(solution_cards) == 3:
            self.solution = tuple(solution_cards)
        # Update target room for movement
        self.update_target_room()
    def get_card_type(self, card: str):
        if card in {character.name for character in characters}:
            return "character"
        if card in {weapon.name for weapon in weapons}:
            return "weapon"
        return "room"
    def get_cards_of_type(self, card_type: str):
        if card_type == "character":
            return {character.name for character in characters}
        if card_type == "weapon":
            return {weapon.name for weapon in weapons}
        return {room.name for room in ROOMS}
    def update_target_room(self):
        # Choose the best room to move towards
        player = characters[self.player_index]
        # How good a door is depends on both information and distance
        highest_score = 0
        self.target_room = None
        self.target_door = None
        for room in ROOMS:
            # The room with the most possible owners is the most uncertain/highest info
            information = len(self.get_possible_card_owners(room.name))
            if information <= 1:
                continue
            # Get distance to every door except doors of the same room
            if player.room == room.name:
                distance = 0
                doors = [None]
            else:
                doors = [DOORS[door_index] for door_index in room.doors]

            for door in doors:
                if door is None:
                    door_distance = distance
                else:
                    door_distance, _ = self.get_path_to_door(door.position)
                    if door_distance is None:
                        continue
                score = information / (door_distance + 1)
                if score > highest_score:
                    highest_score = score
                    self.target_room = room
                    self.target_door = door

    def get_path_to_door(self, target_position, first_moves=None):
        player = characters[self.player_index]
        start = player.location
        if start == target_position:
            return 0, None

        if first_moves is None:
            first_moves = get_valid_move_options(player)

        queue = deque()
        visited = {start}
        for direction, new_position in first_moves.items():
            if new_position in visited:
                continue
            visited.add(new_position)
            queue.append((direction, new_position, 1))

        while queue:
            first_direction, position, distance = queue.popleft()
            if position == target_position:
                return distance, first_direction

            next_player = copy(player)
            next_player.location = position
            next_player.room = None
            for _, next_position in get_valid_move_options(next_player).items():
                if next_position in visited:
                    continue
                visited.add(next_position)
                queue.append((first_direction, next_position, distance + 1))

        return None, None

    def choose_informative_card(self, cards):
        # The card with the most possible owners is the most uncertain/highest info
        best_cards = []
        highest_possible_owners = 0
        for card in cards:
            possible_owners = len(self.get_possible_card_owners(card.name))
            if possible_owners > highest_possible_owners:
                best_cards = [card]
                highest_possible_owners = possible_owners
            elif possible_owners == highest_possible_owners:
                best_cards.append(card)
        return random.choice(best_cards)

    def choose_move(self, options: dict):
        if not options:
            return None
        if self.target_door is None:
            return random.choice(list(options))

        _, direction = self.get_path_to_door(self.target_door.position, options)
        if direction is not None:
            return direction
        return random.choice(list(options))

    def make_suggestion(self):
        suggested_character = self.choose_informative_card(characters)
        suggested_weapon = self.choose_informative_card(weapons)
        return suggested_character, suggested_weapon