import random


def main() -> None:
    """Transform player names and scores using comprehensions."""
    players = [
        "Alice", "bob", "Charlie", "dylan", "Emma", "Gregory", "john",
        "kevin", "Liam",
    ]
    capitalized_players = [name.capitalize() for name in players]
    initially_capitalized = [name for name in players
                             if name == name.capitalize()]
    scores = {name: random.randint(1, 1000) for name in capitalized_players}
    average = round(sum(scores.values()) / len(scores), 2)
    high_scores = {name: score for name, score in scores.items()
                   if score > average}
    print("=== Game Data Alchemist ===\n")
    print(f"Initial list of players: {players}")
    print(f"New list with all names capitalized: {capitalized_players}")
    print(f"New list of capitalized names only: {initially_capitalized}\n")
    print(f"Score dict: {scores}")
    print(f"Score average is {average}")
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    main()
