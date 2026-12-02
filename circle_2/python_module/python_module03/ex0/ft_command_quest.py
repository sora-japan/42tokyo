import sys


def main() -> None:
    print("=== Command Quest ===")
    argc = len(sys.argv)
    print(f"Program name: {sys.argv[0]}")
    if argc == 1:
        print("No arguments provided!")
    else:
        i = 1
        print(f"Arguments received: {argc - 1}")
        for arg in sys.argv[1:]:
            print(f"Argument {i}: {arg}")
            i += 1
    print(f"Total arguments: {argc}")


if __name__ == "__main__":
    main()
