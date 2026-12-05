import random
from board import characters, weapons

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
        return random.choice(characters).name, random.choice(weapons).name