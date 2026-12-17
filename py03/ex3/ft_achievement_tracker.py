import random

ACHIEVEMENTS = [
    "First Steps", "Boss Slayer", "Speed Runner", "Treasure Hunter",
    "Master Explorer", "Crafting Genius", "World Savior", "Untouchable",
    "Collector Supreme", "Strategist", "Survivor", "Sharp Mind",
    "Unstoppable", "Hidden Path Finder",
]


def gen_player_achievements() -> set[str]:
    count = random.randint(5, 9)
    return set(random.sample(ACHIEVEMENTS, count))


def main() -> None:
    print("=== Achievement Tracker System ===")
    names = ["Alice", "Bob", "Charlie", "Dylan"]
    sets = [gen_player_achievements() for _ in names]
    for i in range(len(names)):
        print(f"Player {names[i]}: {sets[i]}")

    all_found: set[str] = set()
    for achieved in sets:
        all_found = all_found.union(achieved)
    print(f"All distinct achievements: {all_found}")

    common = set(ACHIEVEMENTS)
    for achieved in sets:
        common = common.intersection(achieved)
    print(f"Common achievements: {common}")

    for i in range(len(names)):
        others: set[str] = set()
        for j in range(len(names)):
            if j != i:
                others = others.union(sets[j])
        print(f"Only {names[i]} has: {sets[i].difference(others)}")

    for i in range(len(names)):
        missing = set(ACHIEVEMENTS).difference(sets[i])
        print(f"{names[i]} is missing: {missing}")


if __name__ == "__main__":
    main()
