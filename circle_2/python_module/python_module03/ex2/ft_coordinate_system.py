import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        user_input = input(
            "Enter new coordinates as floats in format 'x,y,z': "
        )
        parts = user_input.split(",")
        try:
            _, _, _ = parts
        except ValueError:
            print("Invalid syntax")
            continue
        values: list[float] = []
        try:
            for part in parts:
                values += [float(part)]
        except ValueError as e:
            print(f"Error on parameter '{part}': {e}")
            continue
        return (values[0], values[1], values[2])


def get_distance(
    pos1: tuple[float, float, float], pos2: tuple[float, float, float]
) -> float:
    dx = pos2[0] - pos1[0]
    dy = pos2[1] - pos1[1]
    dz = pos2[2] - pos1[2]
    return math.sqrt(dx**2 + dy**2 + dz**2)


def main() -> None:
    print("=== Game Coordinate System ===")
    print()
    print("Get a first set of coordinates")
    first_pos = get_player_pos()
    print(f"Got a first tuple: {first_pos}")
    print(f"It includes: X={first_pos[0]}, Y={first_pos[1]}, Z={first_pos[2]}")
    dist_to_center = get_distance(first_pos, (0.0, 0.0, 0.0))
    print(f"Distance to center: {round(dist_to_center, 4)}")
    print()
    print("Get a second set of coordinates")
    second_pos = get_player_pos()
    dist_between = get_distance(first_pos, second_pos)
    print(
        f"Distance between the 2 sets of coordinates: {round(dist_between, 4)}"
    )


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nInput cancelled. Exiting.")
