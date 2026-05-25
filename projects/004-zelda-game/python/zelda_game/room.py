class Room:
    """Represents a room in the game world."""
    def __init__(self, name:str, description:str) -> None:
        """Initializes a room.

                Args:

                    name (str): The name of the room.

                    description (str): A textual description of the room.

                """
        self.name = name
        self.description = description
        self.monster = None
        self.exits = {"north": None, "south": None, "east": None, "west": None}
        self.items = []