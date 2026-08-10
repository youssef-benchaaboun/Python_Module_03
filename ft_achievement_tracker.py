import random


def gen_player_achievements(achievements: list[str]) -> set[str]:
    number_achievements = random.randint(1, len(achievements))
    return set(random.sample(achievements, number_achievements))


if __name__ == "__main__":
    achievements = [
        "Crafting Genius",
        "Strategist",
        "World Savior",
        "Speed Runner",
        "Survivor",
        "Master Explorer",
        "Treasure Hunter",
        "Unstoppable",
        "First Steps",
        "Collector Supreme",
        "Untouchable",
        "Sharp Mind",
        "Boss Slayer",
    ]

    alice = gen_player_achievements(achievements)
    bob = gen_player_achievements(achievements)
    charlie = gen_player_achievements(achievements)
    dylan = gen_player_achievements(achievements)

    all_achievements = set(achievements)

    print(f"Player Alice: {alice}\n")
    print(f"Player Bob: {bob}\n")
    print(f"Player Charlie: {charlie}\n")
    print(f"Player Dylan: {dylan}\n")

    print(
        "All distinct achievements: "
        f"{alice.union(bob, charlie, dylan)}\n"
    )

    print(
        "Common achievements: "
        f"{alice.intersection(bob, charlie, dylan)}\n"
    )

    print(
        f"Only Alice has: "
        f"{alice.difference(bob, charlie, dylan)}"
    )
    print(
        f"Only Bob has: "
        f"{bob.difference(alice, charlie, dylan)}"
    )
    print(
        f"Only Charlie has: "
        f"{charlie.difference(alice, bob, dylan)}"
    )
    print(
        f"Only Dylan has: "
        f"{dylan.difference(alice, bob, charlie)}\n"
    )

    print(
        f"Alice is missing: "
        f"{all_achievements.difference(alice)}"
    )
    print(
        f"Bob is missing: "
        f"{all_achievements.difference(bob)}"
    )
    print(
        f"Charlie is missing: "
        f"{all_achievements.difference(charlie)}"
    )
    print(
        f"Dylan is missing: "
        f"{all_achievements.difference(dylan)}"
    )