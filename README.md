# Cluedo
A Cluedo game for 1-6 human players using the CLI and only built-in Python modules. Remaining character seats are filled with AI players.

## How to run
Clone the repository
```text
git clone git@github.com:KenTheNoob/KennethCheng_Project2_SourceCode.git
```

Navigate to the source code directory
```text
cd KennethCheng_Project2_SourceCode
```
Run the program
```text
python main.py
```
## Code layout
- board.py: contains the board, rooms, secret passageways, players, weapons, cards, and movement validation.
- knowledge.py: contains information tracking for humans and the clue sheet.
- ui.py: displays the board and clue sheet and contains ui helper functions.
- ai.py: contains the AI player, decision making, and inference engine.
- main.py: contains game setup and turn taking.

## How to Play
The board and rules are based on [Wikipedia](https://en.wikipedia.org/wiki/Cluedo).
The game can be started with the main.py file which is recommended to be run in a large terminal to make viewing the UI easier. All actions involve typing into the command line interface following the displayed instructions.

## Assumptions
Some rules are vague or differ based on the source so some assumptions must be made:

**Movement**
- Players must move the exact amount of squares they roll with one die without stopping midway unless entering a room or running out of available movement options.
- Doorways can be blocked by players, but they would still be forced to move on their turn.
- There are no adjacent rooms in the board used, but exiting a room consumes a movement point.
- Entering a room (or using a secret passageway) immediately stops movement.
- Players may exit a room from any of the doors in the room, regardless of the one they used to enter the room.

**Suggestions**
- Players in a room may stay in the room and make a suggestion without rolling the die.
- Entering a room (or using a secret passageway) forces the player to make a suggestion.

**Accusations**
- Players can choose whether or not to make an accusation after a suggestion
- Players may make an accusation at any point on their turn without moving to the center or being in a room.
- A player who makes an incorrect accusation loses future turns, but must still refute suggestions and can be moved by suggestions.
- While in a room, a player may exit through any unblocked door belonging to that room.

## AI Agent
After human turns are over, the AI automatically chooses actions such as moving, suggesting, and accusing. Most of the display for AI turns is skipped unless the AI makes a suggestion in which case the game is paused until the user presses enter so that they can see what the AI suggested and the resulting refutations.