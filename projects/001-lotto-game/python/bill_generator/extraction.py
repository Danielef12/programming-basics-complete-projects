import random
from typing import List


class Utility:
    """Utility class providing helper methods for Lotto operations."""

    def get_ruota() -> List[str]:
        """Returns the list of available Lotto wheels.

        Returns:
            List[str]: A list containing the names of all Lotto wheels.
        """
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
            "Venezia"
        ]
        return ruote


class Extraction:
    """Handles the generation and display of Lotto extractions."""

    def __init__(self) -> None:
        """Initializes the Extraction instance.

        Attributes:
            utility (Utility): Reference to the Utility class for helper methods.
            extractions (dict[str, list[int]]): Dictionary storing extracted numbers for each wheel.
        """
        self.utility: Utility = Utility
        self.extractions: dict[str, list[int]] = {}

    def start_extraction(self) -> dict[str, list[int]]:
        """Generates random extractions for each Lotto wheel.

        For each wheel, this method generates 5 unique random numbers
        between 1 and 90 and stores them in the `extractions` dictionary.

        Returns:
            dict[str, list[int]]: A dictionary where keys are wheel names
            and values are lists of extracted numbers.
        """
        for ruote in self.utility.get_ruota():
            numbers_extracted: list[int] = []
            while len(numbers_extracted) < 5:
                numbers: int = random.randint(1, 90)
                if numbers not in numbers_extracted:
                    numbers_extracted.append(numbers)
                    self.extractions[ruote] = numbers_extracted
        return self.extractions

    def print_extractions(self) -> None:
        """Prints the extracted numbers for each Lotto wheel.

        The output is formatted for readability, showing each wheel
        followed by its extracted numbers.
        """
        print("\nExtractions Number:\n")
        for ruote, numbers_extracted in self.extractions.items():
            numbers_str: str = " ".join(str(n) for n in numbers_extracted)
            print(f"{ruote}: {numbers_str}")