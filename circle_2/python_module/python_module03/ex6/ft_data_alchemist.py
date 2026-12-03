import random


PLAYERS = [
    "Alice",
    "bob",
    "Charlie",
    "dylan",
    "Emma",
    "Gregory",
    "john",
    "kevin",
    "Liam",
]

if __name__ == "__main__":
    print("=== Game Data Alchemist ===")
    print()
    print(f"Initial list of players: {PLAYERS}")
    all_capitalized = [player.capitalize() for player in PLAYERS]
    print(f"New list with all names capitalized: {all_capitalized}")
    capitalized_only = [
        player for player in PLAYERS if player == player.capitalize()
    ]
    print(f"New list of capitalized names only: {capitalized_only}")
    print()
    scores = {player: random.randint(1, 999) for player in all_capitalized}
    print(f"Score dict: {scores}")
    average = sum(scores.values()) / len(scores)
    print(f"Score average is {round(average, 2)}")
    high_scores = {
        player: scores[player] for player in scores if scores[player] > average
    }
    print(f"High scores: {high_scores}")
