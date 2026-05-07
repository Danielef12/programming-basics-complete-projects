class Utility:
    """Utility class providing helper methods for CLI interactions."""

    @staticmethod
    def print_list(items: list[str]) -> None:
        """Prints a numbered list of items.

        Args:
            items (list[str]): List of strings to be displayed.
        """
        for i, item in enumerate(items, start=1):
            print(f"{i}. {item}")

    @staticmethod
    def select_from_list(items: list[str], prompt: str) -> int | None:
        """Prompts the user to select an item from a list.

        The user must input a number corresponding to the item index.

        Args:
            items (list[str]): List of selectable items.
            prompt (str): Message displayed to the user for input.

        Returns:
            int | None: The selected index (0-based) if valid, otherwise None.
        """
        while (choice := input(prompt)) is not None:
            if choice.isdigit():
                index = int(choice)
                if 1 <= index <= len(items):
                    return index - 1
            print("Invalid choice, try again.\n")
        return None


class Ruote:
    """Represents a collection of Lotto wheels loaded from a file.

    Attributes:
        filename (str): Path to the file containing wheel names.
        _ruote (list[str]): List of wheel names.
    """

    def __init__(self, filename: str) -> None:
        """Initializes the Ruote instance and loads data from file.

        Args:
            filename (str): Path to the file containing wheel names.
        """
        self.filename: str = filename
        self._ruote: list[str] = []
        self._load_data()

    def _load_data(self) -> None:
        """Loads wheel names from the file into the internal list.

        Raises:
            FileNotFoundError: If the specified file does not exist.
        """
        try:
            with open(self.filename, 'r', encoding='utf-8') as file:
                self._ruote = [line.strip() for line in file if line.strip()]
        except FileNotFoundError:
            raise FileNotFoundError(f"File {self.filename} not found.")

    def get_ruote(self) -> list[str]:
        """Returns the list of loaded wheel names.

        Returns:
            list[str]: List of wheel names.
        """
        return self._ruote

    def print_ruote(self) -> None:
        """Prints all available wheel names as a numbered list."""
        for i, ruota in enumerate(self._ruote, start=1):
            print(f"{i}. {ruota}")

    def select_ruote(self) -> str:
        """Prompts the user to select a wheel.

        Returns:
            str: The selected wheel name.
        """
        index = Utility.select_from_list(self._ruote, "Select a ruota: ")
        return self._ruote[index]


class Giocate:
    """Represents Lotto bet types loaded from a file.

    Each bet type is associated with a numeric value.

    Attributes:
        filename (str): Path to the file containing bet types.
        _giocata (dict[str, int]): Dictionary mapping bet names to values.
    """

    def __init__(self, filename: str):
        """Initializes the Giocate instance and loads data from file.

        Args:
            filename (str): Path to the file containing bet types.
        """
        self.filename = filename
        self._giocata: dict[str, dict] = {}
        self._load_data()

    def _load_data(self) -> None:
        """Loads giocata rules from the configuration file.

            Expected file format:

                giocata:min_number:quota

            Example:

                ambo:2:250

                terno:3:4500

            Each line is parsed and stored inside the `_giocata`

            dictionary using the following structure:

                {

                    "ambo": {

                        "min_number": 2,

                        "quota": 250

                    }

                }

            Raises:

                FileNotFoundError:

                    If the specified file does not exist.

                ValueError:

                    If a line has an invalid format or contains

                    non-numeric values where integers are expected.

            """
        try:
            with open(self.filename, 'r', encoding='utf-8') as file:
                for line in file:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        name, min_number, quota = line.split(":", 2)
                        self._giocata[name] = {
                            "min_number": int(min_number),
                            "quota": int(quota)
                        }
                    except ValueError:
                        raise ValueError(f"Invalid format: {line}")
        except FileNotFoundError:
            raise FileNotFoundError(f"File {self.filename} not found.")


    def get_giocata(self) -> dict[str, dict]:
        """Returns all available bet types.

        Returns:
            dict[str, int]: Dictionary of bet names and their values.
        """
        return self._giocata


    def _get_min_numbers(self, name: str) -> int:
        """Returns the minimum number of numbers available for a given bet.
        Args:
            name(str): the bet type name.

        Return:
            int: Minimum number required for a given bet.
        """
        return self._giocata[name]["min_number"]

    def _get_quota(self, name: str) -> int:
        """Returns the payout multiplier for a given bet."""
        return self._giocata[name]["quota"]

    def print_giocata(self) -> None:
        """Prints all available bet types as a numbered list."""
        for i, giocata in enumerate(self._giocata, start=1):
            print(f"{i}. {giocata}")


    def select_giocata(self) -> tuple[str, int]:
        """Prompts the user to select a bet type.

        Returns:
            tuple[str, int]: A tuple containing the selected bet name
            and its associated value.
        """
        keys = list(self._giocata.keys())
        index = Utility.select_from_list(keys, "Select a giocata: ")
        selected = keys[index]
        return selected, self._giocata[selected]["min_number"]





