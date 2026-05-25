from zelda_game.room import Room
from zelda_game.item import Weapon, Treasure, Item
from zelda_game.monster import Monster
from zelda_game.file_manager import read_text_file, load_game_data


class Castle:
    """Represents the game world composed of interconnected rooms.

    The Castle is responsible for:
    - Building rooms from raw data
    - Connecting rooms via directional exits
    - Placing items inside rooms
    - Placing monsters inside rooms
    - Unlocking hidden passages when conditions are met
    """

    def __init__(self, rooms_data: dict) -> None:
        """Initializes the Castle by building its structure from data.

        Args:
            rooms_data (dict): Raw data describing rooms, connections,
                items, and monsters.
        """
        self.rooms = {}
        self._build_rooms(rooms_data)
        self._connect_rooms(rooms_data)
        self._place_items(rooms_data)
        self._place_monster(rooms_data)

    def _build_rooms(self, rooms_data: dict) -> None:
        """Creates Room objects from raw data and stores them in the castle.

        Args:
            rooms_data (dict): Dictionary containing room definitions.
        """
        for room_number, room_data in rooms_data.items():
            self.rooms[int(room_number)] = Room(
                room_number,
                room_data["description"]
            )

    def _connect_rooms(self, rooms_data: dict) -> None:
        """Links rooms together based on directional connections.

        Args:
            rooms_data (dict): Dictionary containing room connection data.
        """
        for room_number, room_data in rooms_data.items():
            for direction in ["north", "south", "east", "west"]:
                if room_data[direction] is not None and room_data[direction] != "exit":
                    neighbor_number = int(room_data[direction])
                    self.rooms[int(room_number)].exits[direction] = self.rooms[neighbor_number]

    def unlock_passage(self, monster_name: str) -> None:
        """Unlocks hidden passages depending on defeated monsters.

        Args:
            monster_name (str): Name of the defeated monster.

        Note:
            This method modifies the map dynamically by creating new connections.
        """
        if monster_name == "Medusa":
            self.rooms[5].exits["south"] = self.rooms[8]
            self.rooms[8].exits["north"] = self.rooms[5]

        elif monster_name == "Dracula":
            self.rooms[6].exits["south"] = self.rooms[9]
            self.rooms[9].exits["north"] = self.rooms[6]

    def _place_items(self, rooms_data: dict) -> None:
        """Places items in their respective rooms.

        Args:
            rooms_data (dict): Dictionary containing item placement data.
        """
        for room_number, room_data in rooms_data.items():
            for item in room_data['items']:

                if item['type'] == 'weapon':
                    weapon = Weapon(item['name'], item['value'], item['target'])
                    self.rooms[int(room_number)].items.append(weapon)

                elif item['type'] == 'treasure':
                    treasure = Treasure(item["name"], item['value'])
                    self.rooms[int(room_number)].items.append(treasure)

                elif item['type'] == 'special':
                    special_item = Item(item['name'], item['value'])
                    self.rooms[int(room_number)].items.append(special_item)

    def _place_monster(self, rooms_data: dict) -> None:
        """Places monsters in the appropriate rooms.

        Args:
            rooms_data (dict): Dictionary containing monster data.
        """
        for room_number, room_data in rooms_data.items():
            if room_data["monster"] is not None:
                monster_data = room_data["monster"]
                monster = Monster(
                    monster_data["name"],
                    monster_data['weapon_needed']
                )
                self.rooms[int(room_number)].monster = monster








