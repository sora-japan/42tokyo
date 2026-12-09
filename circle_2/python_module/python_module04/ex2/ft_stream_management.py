import sys
import typing


def display_content(text: str) -> None:
    print("---")
    print()
    print(text)
    print("---")


def read_archive(path: str) -> str | None:
    print(f"Accessing file '{path}'")
    try:
        f: typing.IO[str] = open(path, "r", encoding="utf-8")
    except OSError as e:
        sys.stdout.flush()
        print(f"[STDERR] Error opening file '{path}': {e}", file=sys.stderr)
        return None

    text: str | None = None
    try:
        text = f.read()
        display_content(text)
    except (UnicodeDecodeError, OSError) as e:
        sys.stdout.flush()
        print(f"[STDERR] Error reading file '{path}': {e}", file=sys.stderr)
    finally:
        f.close()
        print(f"File '{path}' closed.")
    return text


def transform_data(text: str) -> str:
    new_text = ""
    for line in text.splitlines():
        new_text += line + "#\n"
    return new_text


def save_archive(filename: str, text: str) -> None:
    print(f"Saving data to '{filename}'")
    try:
        f: typing.IO[str] = open(filename, "w", encoding="utf-8")
    except OSError as e:
        sys.stdout.flush()
        print(
            f"[STDERR] Error opening file '{filename}': {e}", file=sys.stderr
        )
        print("Data not saved.")
        return

    try:
        f.write(text)
        f.flush()
        print(f"Data saved in file '{filename}'.")
    except OSError as e:
        sys.stdout.flush()
        print(
            f"[STDERR] Error writing file '{filename}': {e}", file=sys.stderr
        )
        print("Data not saved.")
    finally:
        f.close()


def main() -> None:
    program_name = sys.argv[0]
    try:
        path = sys.argv[1]
    except IndexError:
        print(f"Usage: {program_name} <file>")
        return

    print("=== Cyber Archives Recovery & Preservation ===")
    text = read_archive(path)
    if text is None:
        return

    print()
    print("Transform data:")
    new_text = transform_data(text)
    display_content(new_text)

    try:
        sys.stdout.write("Enter new file name (or empty): ")
        sys.stdout.flush()
        user_input = sys.stdin.readline()
        filename = user_input.rstrip("\n")
    except KeyboardInterrupt:
        print()
        print("Not saving data.")
        return
    if filename == "":
        print("Not saving data.")
        return
    save_archive(filename, new_text)


if __name__ == "__main__":
    main()
