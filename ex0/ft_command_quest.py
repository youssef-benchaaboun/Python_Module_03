import sys


def main() -> None:
    """Display all command-line arguments and their count."""
    arguments = sys.argv[1:]
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")
    if len(arguments) == 0:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {len(arguments)}")
        index = 1
        for argument in arguments:
            print(f"Argument {index}: {argument}")
            index += 1
    print(f"Total arguments: {len(sys.argv)}")


if __name__ == "__main__":
    main()
