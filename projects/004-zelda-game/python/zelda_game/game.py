from zelda_game.file_manager import read_text_file, load_game_data
from zelda_game.player import Player
from zelda_game.castle import Castle
from zelda_game.user_interface import UserInterface


class Game:
    """Main game controller.

    This class is responsible for:
    - Loading game assets (texts and map data)
    - Initializing the game world (Castle)
    - Creating the player
    - Managing the main game loop and user commands
    """

    def __init__(self) -> None:
        """Initializes the game state and loads all required resources."""
        self.text = self._load_text()
        self.castle = self._initialize_castle()
        self.player = self._create_player()

    def _load_text(self) -> dict:
        """Loads all game narrative text from files.

        Returns:
            dict: A dictionary containing start, win, and lose messages.
        """
        start = read_text_file("zelda_game/text/start.txt")
        end_win = read_text_file("zelda_game/text/end_win.txt")
        end_lose = read_text_file("zelda_game/text/end_lose.txt")

        return {
            "start": start,
            "end_win": end_win,
            "end_lose": end_lose
        }

    def _initialize_castle(self) -> Castle:
        """Loads the map data and builds the Castle world.

        Returns:
            Castle: The initialized game world.
        """
        data_room = load_game_data("zelda_game/text/rooms.json")
        return Castle(data_room["rooms"])

    def _create_player(self) -> Player:
        """Creates the player character and places it in the starting room.

        Returns:
            Player: The initialized player instance.
        """
        player_name = UserInterface.get_knight_name()
        return Player(player_name, self.castle.rooms[1])

    def _get_position(self):
        """Returns the current room where the player is located.

        Returns:
            Room: The player's current room.
        """
        return self.player.current_room

    def _handle_command(self) -> None:
        """Main game loop that processes user input commands.

        Supported commands:
            MOVE <direction>
            PICK <item>
            DROP <item>
            ATTACK
            LOOK
            EXIT

        The loop continues until the game ends (win/lose/exit condition).
        """
        while True:
            command = input(
                f"{UserInterface.YELLOW}What do you want to do? "
            ).strip().split()

            action = command[0].upper()
            next_action = " ".join(command[1:]).lower() if len(command) > 1 else None

            match action:

                case "MOVE":
                    if self.player.move(next_action):
                        UserInterface.show_room(self.player.current_room)
                        UserInterface.show_inventory(self.player.inventory)
                        UserInterface.show_money(self.player.coin)

                case "PICK":
                    if self.player.pick(next_action) == "princess":
                        UserInterface.print_message(
                            self.text["end_win"],
                            UserInterface.PURPLE
                        )
                        break

                case "DROP":
                    self.player.drop(next_action)

                case "ATTACK":
                    result = self.player.attack()

                    if result == "killed":
                        self.castle.unlock_passage(
                            self.player.current_room.monster.name
                        )
                    elif result == "dead":
                        UserInterface.print_message(
                            self.text["end_lose"],
                            UserInterface.PURPLE
                        )
                        break
                    else:
                        print("There is no monster here!")

                case "LOOK":
                    self.player.look()

                case "EXIT":
                    if self.player.exit():
                        UserInterface.print_message(
                            self.text["end_win"],
                            UserInterface.PURPLE
                        )
                    else:
                        UserInterface.print_message(
                            self.text["end_lose"],
                            UserInterface.PURPLE
                        )
                    break

                case _:
                    UserInterface.print_message(
                        "Invalid command, try again",
                        UserInterface.PURPLE
                    )

    def run(self) -> None:
        """Starts the game loop and displays the initial state."""
        UserInterface.print_message(self.text["start"], UserInterface.PURPLE)

        UserInterface.show_room(self.player.current_room)
        UserInterface.show_inventory(self.player.inventory)
        UserInterface.show_money(self.player.coin)

        self._handle_command()