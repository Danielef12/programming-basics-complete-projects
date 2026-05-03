import random
from bill_generator.rules import Ruote


class Extraction:
    """Generates and manages Lotto extractions for each wheel.

    Attributes:
        extractions (dict[str, list[int]]): Mapping between wheel names
            and their extracted numbers.
    """

    def __init__(self) -> None:
        """Initializes an empty extraction container."""
        self.extractions: dict[str, list[int]] = {}

    def start_extraction(self) -> dict[str, list[int]]:
        """Generates random extractions for each Lotto wheel.

        For each wheel (excluding "Tutte"), generates 5 unique random
        numbers between 1 and 90.

        Returns:
            dict[str, list[int]]: Dictionary where keys are wheel names
            and values are lists of 5 unique extracted numbers.
        """
        ruote = Ruote("ruote.txt")
        for ruota in ruote.get_ruote():
            if ruota == "Tutte":
                continue

            numbers_extracted: list[int] = []
            while len(numbers_extracted) < 5:
                number: int = random.randint(1, 90)
                if number not in numbers_extracted:
                    numbers_extracted.append(number)

            self.extractions[ruota] = numbers_extracted

        return self.extractions

    def print_extractions(self) -> None:
        """Prints all generated extractions grouped by wheel.

        The output displays each wheel followed by its extracted numbers
        in a readable format.
        """
        print("\nExtractions Number:\n")
        for ruota, numbers_extracted in self.extractions.items():
            numbers_str: str = " ".join(str(n) for n in numbers_extracted)
            print(f"{ruota}: {numbers_str}")