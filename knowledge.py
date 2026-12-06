from board import ALL_CARDS, ROOMS, Character, characters, weapons
from ui import choose_card

class Knowledge:
    def __init__(self, player_name: str, initial_cards: list):
        self.player_name = player_name
        self.remaining_cards = set()
        self.eliminated_cards = set()
        self.clue_sheet = {}
        for card in ALL_CARDS:
            self.clue_sheet[card] = {character.name : "" for character in characters}
            self.clue_sheet[card]["Case"] = ""
            self.remaining_cards.add(card)
        for card in initial_cards:
            self.eliminate_card(card)
            self.adjust_clue_sheet(card, player_name, "O")
    
    def eliminate_card(self, card: str):
        self.eliminated_cards.add(card)
        self.remaining_cards.discard(card)
    
    def adjust_clue_sheet(self, card = None, cell = None, mark = None):
        if card is None:
            print("Choosing card/row")
            choice = choose_card(["character", "weapon", "location"])
            if choice == 0:
                card = characters[choose_card(characters)].name
            elif choice == 1:
                card = weapons[choose_card(weapons)].name
            elif choice == 2:
                card = ROOMS[choose_card(ROOMS)].name
        if cell is None:
            print("Choosing player/column")
            cells = characters+[Character("Case", "", ())]
            cell = cells[choose_card(cells)].name
        if mark is None:
            while True:
                mark = input("Type a mark: ")
                if len(mark) <= 6:
                    break
                print("Mark is too long(maximum length 6)")
        self.clue_sheet[card][cell] = mark

    def adjust_clue_sheet_with_ai(self):
        # Get AI agent knowledge
        player = None
        for character in characters:
            if character.name == self.player_name:
                player = character
        known_solution_cards = player.clue_sheet_ai_helper.known_solution_cards
        eliminated_solution_cards = player.clue_sheet_ai_helper.eliminated_solution_cards
        known_player_cards = player.clue_sheet_ai_helper.known_player_cards
        eliminated_player_cards = player.clue_sheet_ai_helper.eliminated_player_cards
        # Reset clue sheet
        for card in ALL_CARDS:
            self.clue_sheet[card] = {character.name : "" for character in characters}
            self.clue_sheet[card]["Case"] = ""
        for card in known_solution_cards:
            self.clue_sheet[card]["Case"] = "O"
        for card in eliminated_solution_cards:
            self.clue_sheet[card]["Case"] = "X"
        for character in characters:
            for card in known_player_cards[character.name]:
                self.clue_sheet[card][character.name] = "O"
            for card in eliminated_player_cards[character.name]:
                self.clue_sheet[card][character.name] = "X"

            