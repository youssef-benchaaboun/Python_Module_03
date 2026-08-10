import sys


def percentage(dic: dict[str, int], key: str) -> float:
    return round((dic[key] / sum(dic.values())) * 100, 1)


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")

    arguments = sys.argv[1:]
    my_dic: dict[str, int] = {}

    for arg in arguments:
        try:
            key, value = arg.split(":")
        except ValueError:
            print(f"Error - invalid parameter '{arg}'")
            continue

        if key in my_dic.keys():
            print(f"Redundant item '{key}' - discarding")
            continue

        try:
            my_dic[key] = int(value)
        except ValueError as error:
            print(f"Quantity error for '{key}': {error}")

    print(f"Got inventory: {my_dic}")

    print(f"Item list: {list(my_dic.keys())}")

    print(
        f"Total quantity of the {len(my_dic)} items: "
        f"{sum(my_dic.values())}"
    )

    for key in my_dic.keys():
        print(f"Item {key} represents {percentage(my_dic, key)}%")

    if len(my_dic) > 0:
        first_key = list(my_dic.keys())[0]

        most_key = first_key
        least_key = first_key

        for key in my_dic.keys():
            if my_dic[key] > my_dic[most_key]:
                most_key = key

            if my_dic[key] < my_dic[least_key]:
                least_key = key

        print(
            f"Item most abundant: {most_key} "
            f"with quantity {my_dic[most_key]}"
        )

        print(
            f"Item least abundant: {least_key} "
            f"with quantity {my_dic[least_key]}"
        )

    my_dic.update({"magic_item": 1})

    print(f"Updated inventory: {my_dic}")