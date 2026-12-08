import typing
import sys


def main() -> None:
    try:
        path = sys.argv[1]
    except IndexError:
        print("Usage: ft_ancient_text.py <file>")
        return

    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{path}'")
    try:
        f: typing.IO[str] = open(path, "r", encoding="utf-8")
    except OSError as e:
        print(f"Error opening file '{path}': {e}")
        return
    try:
        text: str = f.read()
        print("---")
        print()
        print(text)
        print("---")
    except UnicodeDecodeError as e:
        print(f"Error reading file '{path}': {e}")
    finally:
        f.close()
        print(f"File '{path}' closed.")


if __name__ == "__main__":
    main()
