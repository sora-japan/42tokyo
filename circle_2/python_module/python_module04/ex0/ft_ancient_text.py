import sys
import typing


def display_content(text: str) -> None:
    print("---")
    print()
    print(text)
    print("---")


def read_archive(path: str) -> None:
    print(f"Accessing file '{path}'")
    try:
        f: typing.IO[str] = open(path, "r", encoding="utf-8")
    except OSError as e:
        print(f"Error opening file '{path}': {e}")
        return
    try:
        text: str = f.read()
        display_content(text)
    except (UnicodeDecodeError, OSError) as e:
        print(f"Error reading file '{path}': {e}")
    finally:
        f.close()
        print(f"File '{path}' closed.")


def main() -> None:
    program_name = sys.argv[0]
    try:
        path = sys.argv[1]
    except IndexError:
        print(f"Usage: {program_name} <file>")
        return

    print("=== Cyber Archives Recovery ===")
    read_archive(path)


if __name__ == "__main__":
    main()
