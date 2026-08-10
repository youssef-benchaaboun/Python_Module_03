import sys


def percentage(inventory: dict[str, int], item: str) -> float:
    """Return an item's percentage of the total inventory quantity."""
    total = sum(inventory.values())
    if total == 0:
        return 0.0
    return round(inventory[item] / total * 100, 1)


def main() -> None:
    """Build an inventory from arguments and display its analysis."""
    inventory: dict[str, int] = {}
    print("=== Inventory System Analysis ===")
    for argument in sys.argv[1:]:
        parts = argument.split(":")
        if len(parts) != 2 or parts[0] == "":
            print(f"Error - invalid parameter '{argument}'")
            continue
        item, quantity = parts
        if item in inventory.keys():
            print(f"Redundant item '{item}' - discarding")
            continue
        try:
            inventory[item] = int(quantity)
        except ValueError as error:
            print(f"Quantity error for '{item}': {error}")
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    print(
        f"Total quantity of the {len(inventory)} items: "
        f"{sum(inventory.values())}"
    )
    for item in inventory.keys():
        print(f"Item {item} represents {percentage(inventory, item)}%")
    if len(inventory) > 0:
        first_item = list(inventory.keys())[0]
        most_abundant = first_item
        least_abundant = first_item
        for item in inventory.keys():
            if inventory[item] > inventory[most_abundant]:
                most_abundant = item
            if inventory[item] < inventory[least_abundant]:
                least_abundant = item
        print(
            f"Item most abundant: {most_abundant} "
            f"with quantity {inventory[most_abundant]}"
        )
        print(
            f"Item least abundant: {least_abundant} "
            f"with quantity {inventory[least_abundant]}"
        )
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
