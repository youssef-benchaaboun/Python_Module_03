import random

if __name__ == "__main__":
    list_initialize = ['Alice', 'bob', 'Charlie', 'dylan', 'Emma', 'Gregory', 'john', 'kevin', 'Liam']
    list_capitalize = [name.capitalize() for name in list_initialize]
    list_only_cap = [name for name in list_initialize if name == name.capitalize()]
    score_dict = {key: random.randint(1, 1000) for key in list_capitalize}
    scores = [score_dict[key] for key in score_dict]
    average_score = round(sum(scores) / len(scores), 2)
    higher_scores = {key: score_dict[key] for key in score_dict if score_dict[key] > average_score}

    print("=== Game Data Alchemist ===")
    print(f"Initial list of players: {list_initialize}")
    print(f"New list with all names capitalized: {list_capitalize}")
    print(f"New list of capitalized names only: {list_only_cap}")
    print(f"Score dict: {score_dict}")
    print(f"Score average is {average_score}")
    print(f"High scores: {higher_scores}")