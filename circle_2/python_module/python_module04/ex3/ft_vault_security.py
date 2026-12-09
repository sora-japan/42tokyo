def secure_archive(
    filename: str, mode: str = "r", text: str = ""
) -> tuple[bool, str]:
    if mode not in ["r", "w"]:
        return (False, "Invalid mode")
    try:
        with open(filename, mode, encoding="utf-8") as f:
            if mode == "r":
                read_text = f.read()
                return (True, read_text)
            else:
                f.write(text)
                return (True, "Content successfully written to file")
    except (OSError, ValueError) as e:
        return (False, str(e))


def main() -> None:
    print("=== Cyber Archives Security ===")
    print()
    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))
    print()
    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/master.passwd"))
    print()
    print("Using 'secure_archive' to read from a regular file:")
    result = secure_archive("ancient_fragment.txt")
    print(result)
    print()
    print("Using 'secure_archive' to write previous content to a new file:")
    print(secure_archive("secured_archive.txt", "w", result[1]))


if __name__ == "__main__":
    main()
