import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        user_input = input(
            "Enter new coordinates as floats in format 'x,y,z': "
        )
        parts = user_input.split(",")
        if len(parts) != 3:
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


if __name__ == "__main__":
    print("=== Game Coordinate System ===")
    print()
    print("Get a first set of coordinates")
    result = get_player_pos()
    print(result)
