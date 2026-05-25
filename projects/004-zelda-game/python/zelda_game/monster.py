class Monster:
    """Represents a monster in the game world."""

    def __init__(self, name: str, weapon_needed: str, is_alive: bool = True) -> None:
        """Initializes a monster.

        Args:
            name (str): The name of the monster.
            weapon_needed (str): The weapon required to defeat the monster.
            is_alive (bool, optional): Whether the monster is alive. Defaults to True.
        """
        self.name = name
        self.weapon_needed = weapon_needed
        self.is_alive = is_alive