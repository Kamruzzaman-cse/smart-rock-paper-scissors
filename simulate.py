import random
from collections import Counter

MOVES = ["ROCK", "PAPER", "SCISSORS"]
LOSES_TO = {"SCISSORS": "ROCK", "ROCK": "PAPER", "PAPER": "SCISSORS"}
GAMES = 1000
ROUNDS = 200


def computer_move(last, after):
    # same rule as in rps.py
    if last == "" or not after[last]:
        return random.choice(MOVES)
    guess = after[last].most_common(1)[0][0]
    return LOSES_TO[guess]


def player_move(last, habit):
    # habit = how often the player follows ROCK > PAPER > SCISSORS > ROCK
    if last != "" and random.random() < habit:
        return LOSES_TO[last]
    return random.choice(MOVES)


def computer_win_rate(habit):
    wins = 0
    for game in range(GAMES):
        after = {move: Counter() for move in MOVES}
        last = ""
        for i in range(ROUNDS):
            computer = computer_move(last, after)
            you = player_move(last, habit)
            if computer == LOSES_TO[you]:
                wins += 1
            if last != "":
                after[last][you] += 1
            last = you
    return wins / (GAMES * ROUNDS)


print(f"Fully random: {computer_win_rate(0):.0%}")
print(f"Mild habit:   {computer_win_rate(0.25):.0%}")
print(f"Strong habit: {computer_win_rate(0.6):.0%}")