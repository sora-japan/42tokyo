import random


def gen_player_achievements(achievements: list[str]) -> set[str]:
    k = random.randint(len(achievements) // 3, len(achievements) // 2)
    random_achievements = random.sample(achievements, k=k)
    return set(random_achievements)


def analysis_player_achievements(
    player1: set[str],
    player2: set[str],
    player3: set[str],
    player4: set[str],
    achievements: list[str],
) -> None:
    union_achievements = player1.union(player2, player3, player4)
    print(f"All distinct achievements: {union_achievements}")
    print()
    intersection_achievements = player1.intersection(player2, player3, player4)
    print(f"Common achievements: {intersection_achievements}")
    print()
    print(f"Only Alice has: {player1.difference(player2, player3, player4)}")
    print(f"Only Bob has: {player2.difference(player1, player3, player4)}")
    print(f"Only Charlie has: {player3.difference(player1, player2, player4)}")
    print(f"Only Dylan has: {player4.difference(player1, player2, player3)}")
    print()
    achievements_set = set(achievements)
    print(f"Alice is missing: {achievements_set.difference(player1)}")
    print(f"Bob is missing: {achievements_set.difference(player2)}")
    print(f"Charlie is missing: {achievements_set.difference(player3)}")
    print(f"Dylan is missing: {achievements_set.difference(player4)}")


if __name__ == "__main__":
    achievements = [
        "Speed Runner",
        "World Savior",
        "Survivor",
        "Treasure Hunter",
        "First Steps",
        "Untouchable",
        "Collector Supreme",
        "Unstoppable",
        "Sharp Mind",
        "Strategist",
        "Crafting Genius",
        "Boss Slayer",
        "Master Explorer",
        "Hidden Path Finder",
    ]
    print("=== Achievement Tracker System ===")
    print()
    alice: set[str] = gen_player_achievements(achievements)
    bob: set[str] = gen_player_achievements(achievements)
    charlie: set[str] = gen_player_achievements(achievements)
    dylan: set[str] = gen_player_achievements(achievements)
    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")
    print()
    analysis_player_achievements(alice, bob, charlie, dylan, achievements)
