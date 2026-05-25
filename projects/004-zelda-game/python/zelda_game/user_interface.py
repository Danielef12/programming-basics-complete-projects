
class UserInterface:
    """Handles all user interaction and console output formatting."""

    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    PURPLE = "\033[95m"
    BLUE = "\033[94m"
    RESET = "\033[0m"

    @staticmethod
    def print_message(message:str, color: str = ""):
        """Prints a colored message to the console.

                Args:

                    message (str): The message to display.

                    color (str, optional): ANSI color code. Defaults to no color.

                """
        print(f"{color}{message}{UserInterface.RESET}")


    @staticmethod
    def show_room(room) -> None:
        """Displays the current room state including exits, items, and monsters.

                Args:

                    room: The current Room object.

                """
        UserInterface.print_message(f"Currently you are in Room{room.name}", UserInterface.RED)

        UserInterface.print_message(room.description, UserInterface.RED)
        for direction, linked_room in room.exits.items():
            if linked_room is not None:
                UserInterface.print_message(f"There is a room to your {direction}", UserInterface.CYAN)
        if room.items:
            for item in room.items:
                UserInterface.print_message(f"The {item.name.upper()} is lying on the floor.", UserInterface.WHITE)
        if room.monster:
            if room.monster.is_alive:
                UserInterface.print_message(f"{room.monster.name} is lurking in the shadows...", UserInterface.RED)
            else:
                UserInterface.print_message(f"{room.monster.name} lifeless body lies on the ground.", UserInterface.RED )

    @staticmethod
    def get_knight_name() -> str:
        """Prompts the user to enter a valid knight name.

        Returns:

            str: The validated player name.

        """
        UserInterface.print_message("What is your name?", UserInterface.YELLOW)
        while not (name := input(f"{UserInterface.YELLOW}> {UserInterface.RESET}").strip()):
            UserInterface.print_message("A knight without a name is not really a knight!", UserInterface.YELLOW)
        return name

    @staticmethod
    def show_inventory(inventory: list) -> None:
        """Displays the player's inventory.

                Args:

                    inventory (list): List of Item objects.

                """
        if inventory:
            UserInterface.print_message(f"Your bag contains the following items: " + ", ".join([item.name for item in inventory]), UserInterface.GREEN)
        else:
            UserInterface.print_message("Currently your bag is empty!", UserInterface.GREEN)

    @staticmethod
    def show_money(coins: int) -> None:

        """Displays the player's current coin amount.

        Args:

            coins (int): Number of coins the player has.

        """
        UserInterface.print_message(f"Current cash is: {coins}\n", UserInterface.BLUE)



