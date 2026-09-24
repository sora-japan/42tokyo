#!/usr/bin/env python3
class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        if height < 0:
            self._height = 0.0
            print(f"{self._name.capitalize()}: Error, "
                  f"height can't be negative")
        else:
            self._height = height + 0.0
        if age < 0:
            self._age = 0
            print(f"{self._name.capitalize()}: Error, age can't be negative")
        else:
            self._age = age

    def show(self) -> None:
        print(f"{self._name.capitalize()}: "
              f"{self._height}cm, {self._age} days old")

    def get_height(self) -> float:
        return self._height

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self._name.capitalize()}: Error, "
                  f"height can't be negative")
            print("Height update rejected")
        else:
            self._height = height + 0.0
            print(f"Height updated: {height}cm")

    def get_age(self) -> int:
        return self._age

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self._name.capitalize()}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {self._age} days")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    print("Plant created: ", end="")
    rose.show()

    rose.set_height(25)
    rose.set_age(30)
    print("")
    rose.set_height(-1)
    rose.set_age(-1)
    print("\nCurrent state: ", end="")
    rose.show()
