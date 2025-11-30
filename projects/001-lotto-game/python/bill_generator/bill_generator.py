import random
from typing import List


class BillGenerator:
    """Class to generate numbers, wheels, and play selections."""

    @staticmethod
    def get_numbers(n_numbers: int) -> list[int]:
        """Generates a list of unique random numbers between 1 and 90.

        Args:
            n_numbers (int): Number of numbers to generate.

        Returns:
            List[int]: List of generated numbers.
        """
        numbers: list[int] = []
        while len(numbers) < n_numbers:
            n = random.randint(1, 90)
            if n not in numbers:
                numbers.append(n)
        return numbers

    @staticmethod
    def get_ruota() -> str:
        """Displays available wheels and allows the user to select one.

        Returns:
            str: Wheel selected by the user.
        """
        print("\nChoose a 'ruota' from the list below:\n")
        ruote: List[str] = [
            "Bari",
            "Cagliari",
            "Firenze",
            "Genova",
            "Milano",
            "Napoli",
            "Palermo",
            "Roma",
            "Torino",
            "Venezia",
            "Tutte",
        ]

        while True:
            for i, route in enumerate(ruote, start=1):
                print(f"{i}. {route}")

            if (choice := input("Select a route: ")).isdigit():
                choice = int(choice)
                if 1 <= choice <= len(ruote):
                    return ruote[choice - 1]

            print("Invalid 'ruota', try again.\n")

    @staticmethod
    def giocata() -> tuple[str, int] | None:
        """Displays the available types of play and allows selection.

        Returns:
            Tuple[str, int]: Name of the play and minimum number of numbers required.
        """
        print("\nChoose a 'giocata' from the list below:\n")
        giocate_list: dict[str, int] = {
            "ambata": 2,
            "ambo": 2,
            "terno": 3,
            "quaterna": 4,
            "cinquina": 5,
        }
        keys: List[str] = list(giocate_list.keys())

        for i, play in enumerate(keys, start=1):
            print(f"{i}. {play}")

        while (choice := input("Select a 'giocata': ")) is not None:
            if choice.isdigit() and 1 <= int(choice) <= len(keys):
                selected = keys[int(choice) - 1]
                return selected, giocate_list[selected]
            print("Invalid choice, select a number from the list.\n")
        return None
