# Cluedo
A Cluedo game for 1-6 human players using the CLI and only built-in Python modules. Remainnig players are filled with AI agents.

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
## How to Play
The board and rules are based on [Wikipedia](https://en.wikipedia.org/wiki/Cluedo).

## Assumptions
Some rules are vague or differ based on the source so some assumptions must be made:

**Movement**
- Players must move the exact amount of squares they roll with one die without stopping midway unless entering a room or running out of available movement options.
- Doorways can be blocked by players, but they would still be forced to move on their turn.
- There are no adjacent rooms in the board used, but exiting a room consumes a movement point.
- Entering a room (or using a secret passageway) immediately stops movement.

**Suggestions**
- Players in a room may stay in the room and make a suggestion without rolling the die.
- Entering a room (or using a secret passageway) forces the player to make a suggestion.

**Accusations**
- Players can choose whether or not to make an accusation after a suggestion
- Players may make an accusation at any point on their turn without moving to the center or being in a room.
- A player who makes an incorrect accusation loses future turns, but must still refute suggestions and can be moved by suggestions.
- While in a room, a player may exit through any unblocked door belonging to that room.