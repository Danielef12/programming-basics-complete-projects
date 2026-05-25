class Item:
    """Represents a generic item in the game."""

    def __init__(self, name: str, value: int) -> None:
        """Initializes a generic item.

        Args:
            name (str): The name of the item.
            value (int): The value or score associated with the item.
        """
        self.name = name
        self.value = value


class Weapon(Item):
    """Represents a weapon item that can be used against a specific target."""

    def __init__(self, name: str, value: int, target: str) -> None:
        """Initializes a weapon item.

        Args:
            name (str): The name of the weapon.
            value (int): The value or power of the weapon.
            target (str): The type or name of the monster this weapon is effective against.
        """
        super().__init__(name, value)
        self.target = target


class Treasure(Item):
    """Represents a treasure item that can be collected by the player."""

    def __init__(self, name: str, value: int) -> None:
        """Initializes a treasure item.

        Args:
            name (str): The name of the treasure.
            value (int): The value of the treasure.
        """
        super().__init__(name, value)