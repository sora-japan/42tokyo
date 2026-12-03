import sys


def parse_inventory(args: list[str]) -> dict[str, int]:
    inventory: dict[str, int] = {}
    for arg in args:
        parts = arg.split(":")
        if len(parts) != 2 or not parts[0].strip():
            print(f"Error - invalid parameter '{arg}'")
            continue
        if parts[0] in inventory:
            print(f"Redundant item '{parts[0]}' - discarding")
            continue
        try:
            quantity = int(parts[1])
            if quantity <= 0:
                raise ValueError(
                    f"quantity must be a positive integer: {quantity}"
                )
            inventory.update({parts[0]: quantity})
        except ValueError as e:
            print(f"Quantity error for '{parts[0]}': {e}")
    return inventory


def analyze_inventory(inventory: dict[str, int]) -> None:
    item_names = list(inventory.keys())
    print(f"Item list: {item_names}")
    quantities = list(inventory.values())
    total_quantity = sum(quantities)
    print(f"Total quantity of the {len(item_names)} items: {total_quantity}")
    if inventory:
        least_item = item_names[0]
        least_quantity = inventory[least_item]
        most_item = item_names[0]
        most_quantity = inventory[most_item]
        for item_name in item_names:
            percentage = (inventory[item_name] / total_quantity) * 100
            print(f"Item {item_name} represents {round(percentage, 1)}%")
            if most_quantity < inventory[item_name]:
                most_quantity = inventory[item_name]
                most_item = item_name
            if least_quantity > inventory[item_name]:
                least_quantity = inventory[item_name]
                least_item = item_name
        print(f"Item most abundant: {most_item} with quantity {most_quantity}")
        print(
            f"Item least abundant: {least_item} with quantity {least_quantity}"
        )


def add_item(inventory: dict[str, int], name: str, quantity: int) -> None:
    if name in inventory:
        quantity += inventory[name]
    inventory.update({name: quantity})


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    inventory = parse_inventory(sys.argv[1:])
    print(f"Got inventory: {inventory}")
    analyze_inventory(inventory)
    add_item(inventory, "magic_item", 1)
    print(f"Updated inventory: {inventory}")
