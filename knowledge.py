from board import ALL_CARDS, ROOMS, characters, weapons
from ui import choose_card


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