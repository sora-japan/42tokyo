from typing import Protocol

from ex3 import TransformCreatureFactory


class TransformableCreature(Protocol):
    def describe(self) -> str: ...
    def attack(self) -> str: ...
    def transform(self) -> str: ...
    def revert(self) -> str: ...


def test_creature(creature: TransformableCreature) -> None:
    print(creature.describe())
    print(creature.attack())
    print(creature.transform())
    print(creature.attack())
    print(creature.revert())


def main() -> None:
    print("Testing Creature with transform capability")
    factory = TransformCreatureFactory()
    print(" base:")
    test_creature(factory.create_base())
    print(" evolved:")
    test_creature(factory.create_evolved())


if __name__ == "__main__":
    main()
