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