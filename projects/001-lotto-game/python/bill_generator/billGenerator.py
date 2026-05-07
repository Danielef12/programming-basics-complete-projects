import random
from bill_generator.rules import Ruote, Giocate


class BillGenerator:
    """Provides utility methods to generate Lotto ticket components.

    This class includes methods for generating random numbers,
    selecting a wheel, and choosing a bet type (giocata).
    """

    @staticmethod
    def get_numbers(n_numbers: int) -> list[int]:
        """Generates unique random numbers between 1 and 90.

        Args:
            n_numbers (int): Number of unique numbers to generate.

        Returns:
            list[int]: List of generated unique numbers.
        """
        numbers: list[int] = []
        while len(numbers) < n_numbers:
            n = random.randint(1, 90)
            if n not in numbers:
                numbers.append(n)
        return numbers

    @staticmethod
    def get_ruota() -> str:
        """Prompts the user to select a Lotto wheel.

        Displays the available wheels and returns the selected one.

        Returns:
            str: The wheel selected by the user.
        """
        ruote = Ruote("ruote.txt")
        print("\nChoose a 'ruota' from the list below:\n")
        ruote.print_ruote()
        selection = ruote.select_ruote()
        return selection

    @staticmethod
    def giocata() -> tuple[str, int] | None:
        """Prompts the user to select a bet type (giocata).

        Displays the available bet types and returns the selected one
        along with its associated rule (minimum required matches).

        Returns:
            tuple[str, int] | None: A tuple containing the name of the
            selected bet and its required number of matches. Returns
            None if no valid selection is made.
        """
        giocate = Giocate("giocate.txt")
        print("\nChoose a 'giocata' from the list below:\n")
        giocate.print_giocata()
        return giocate.select_giocata()

    @staticmethod
    def puntata() -> float:
        """Prompts the user to select a bet type (puntata)."""
        while True:
            puntata = float(input("\nEnter a bet amount (puntata): "))
            if puntata > 0 and puntata % 0.5 == 0:
                return puntata
            else:
                print("\nPuntata must be greater than 0 and multiple of 0.5.")

