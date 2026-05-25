from zelda_game.item import Item
from zelda_game.room import Room
from zelda_game.user_interface import UserInterface

class Player:
    """Represents the player character in the game."""
    def __init__(self, name:str, starting_room: Room):
        """Initializes the player.

                Args:

                    name (str): Player name.

                    starting_room (Room): The room where the player starts.

                """
        self.name = name
        self.current_room = starting_room
        self.has_princess = False
        self.inventory:list[Item] = []
        self.coin: int = 0

    def look(self):
        """Displays the current room using the UI."""
        UserInterface.show_room(self.current_room)


    def move(self, direction:str) -> bool:
        """Moves the player to another room if possible.

                Args:

                    direction (str): Direction to move (north, south, east, west).

                Returns:

                    bool: True if movement was successful, otherwise False.

                """
        if direction not in ["north", "south", "east", "west"]:
            print("Invalid direction, try again, use 'north', 'south', 'east', 'west'")

        elif direction in self.current_room.exits and self.current_room.exits[direction] is not None:
            self.current_room = self.current_room.exits[direction]
            print(f"You have successfully been moved to Room: {self.current_room.name}\n")
            return True
        else:
            print("You can't move in this direction")

    def pick(self, item_name: str):
        """Picks up an item from the current room.

                Args:

                    item_name (str): Name of the item to pick.

                Returns:

                    str | None: "princess" if the princess is rescued, otherwise None.

                """
        for current_item in self.current_room.items:
            if current_item.name.lower() == item_name.lower():
                if current_item.name.lower() == "princess":
                    self.has_princess = True
                    print("You freed the Princess!")
                    return "princess"
                elif len(self.inventory) < 10:
                    self.inventory.append(current_item)
                    self.current_room.items.remove(current_item)
                    print(f"You picked up {current_item.name}")
                    return
                else:
                    print("Your bag is full!")
                    return
        print("That item is not in this room")

    def drop(self, item_name: str) -> None:
        """Drops an item from inventory into the current room.

                Args:

                    item_name (str): Name of the item to drop.

                """
        for item in self.inventory:
            if item.name == item_name:
                if len(self.current_room.items) < 5:
                    self.inventory.remove(item)
                    self.current_room.items.append(item)
                    print(f"You dropped {item.name}")

                else:
                    print("You can't drop in this room, no more available space")
                return

            print(f"You dont have {item.name} in your bag")

    def attack(self) -> str:
        """Attacks the monster in the current room.

                Returns:

                    str: Outcome of the attack:

                        - "killed" if monster is defeated

                        - "dead" if player dies

                        - "no_monster" if no monster is present

                """
        if self.current_room.monster and self.current_room.monster.is_alive:
            for item in self.inventory:
                if item.name == self.current_room.monster.weapon_needed:
                    print(f"You killed {self.current_room.monster.name}")
                    self.current_room.monster.is_alive = False
                    return "killed"
            print(f"You cant kill {self.current_room.monster.name} without the {self.current_room.monster.weapon_needed}.")
            print(f"{self.current_room.monster.name} attack, you die.")
            return "dead"
        return "no_monster"

    def exit(self) -> bool:
        """Checks if the player can exit the game.

                Returns:

                    bool: True if the princess has been rescued, otherwise False.

                """
        return self.has_princess




