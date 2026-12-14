from elements import create_fire
from alchemy.potions import strength_potion
from .. import elements


def lead_to_gold() -> str:
    air = elements.create_air()
    strength = strength_potion()
    fire = create_fire()
    return (
        "Recipe transmuting Lead to Gold: "
        f"brew '{air}' and '{strength}' mixed with '{fire}'"
    )
