import math


def get_player_pos() -> tuple[float, float, float]:
    """Keep asking until the user supplies three valid coordinates."""
    while True:
        data = input("Enter new coordinates as floats in format 'x,y,z': ")
        parameters = data.split(",")
        if len(parameters) != 3:
            print("Invalid syntax")
            continue
        try:
            x = float(parameters[0])
            y = float(parameters[1])
            z = float(parameters[2])
        except ValueError as error:
            invalid_parameter = ""
            for parameter in parameters:
                try:
                    float(parameter)
                except ValueError:
                    invalid_parameter = parameter.strip()
                    break
            print(f"Error on parameter '{invalid_parameter}': {error}")
            continue
        return (x, y, z)


def distance(
    first: tuple[float, float, float],
    second: tuple[float, float, float],
) -> float:
    """Return the Euclidean distance between two 3D points."""
    return math.sqrt(
        (second[0] - first[0]) ** 2
        + (second[1] - first[1]) ** 2
        + (second[2] - first[2]) ** 2
    )


def main() -> None:
    """Read two positions and display their relevant distances."""
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinates")
    first = get_player_pos()
    print(f"Got a first tuple: {first}")
    print(f"It includes: X={first[0]}, Y={first[1]}, Z={first[2]}")
    print(f"Distance to center: {round(distance(first, (0, 0, 0)), 4)}\n")
    print("Get a second set of coordinates")
    second = get_player_pos()
    print(
        "Distance between the 2 sets of coordinates: "
        f"{round(distance(first, second), 4)}"
    )


if __name__ == "__main__":
    main()
