from bill_generator.extraction import Extraction
from bill_generator.bill import Bill
from bill_generator.rules import Giocate


class WinningBill:
    """Evaluates whether a Lotto ticket is a winning one.

    This class compares the numbers on a given ticket (`Bill`) with
    the extracted numbers and determines if the ticket satisfies
    the winning conditions based on the selected bet type.

    Attributes:
        bill (Bill): The Lotto ticket to evaluate.
        extractions (Extraction): Object containing extraction results.
        winning_numbers (list[int]): List of matched numbers between
            the ticket and the extractions.
    """

    def __init__(self, bill: Bill, extractions: Extraction):
        """Initializes a WinningBill instance.

        Args:
            bill (Bill): The Lotto ticket to evaluate.
            extractions (Extraction): Object containing extracted numbers
                for each wheel.
        """
        self.bill = bill
        self.extractions = extractions
        self.winning_numbers: list[int] = []

    def retrieve_winning_bill(self) -> bool:
        """Determines whether the ticket is a winning one.

        If the ticket is played on all wheels ("Tutte"), the method checks
        against every wheel. Otherwise, it checks only the selected wheel.

        The ticket is considered winning if the number of matched numbers
        is greater than or equal to the required amount defined by the
        selected bet type (giocata).

        Returns:
            bool: True if the ticket is a winning one, False otherwise.
        """
        giocate_rules = Giocate("giocate.txt").get_giocata()
        ruota = self.bill.ruota

        if ruota == "Tutte":
            for extracted_numbers in self.extractions.values():
                self._compare_numbers(extracted_numbers)
        else:
            extracted_numbers = self.extractions.get(ruota, [])
            self._compare_numbers(extracted_numbers)

        required = giocate_rules[self.bill.giocata]["min_number"]
        return len(self.winning_numbers) >= required

    def _compare_numbers(self, extracted_numbers: list[int]) -> None:
        """Compares ticket numbers with extracted numbers.

        Matching numbers are added to `winning_numbers`, avoiding duplicates.

        Args:
            extracted_numbers (list[int]): List of numbers extracted for
                a specific wheel.
        """
        for number in self.bill.numbers:
            if number in extracted_numbers and number not in self.winning_numbers:
                self.winning_numbers.append(number)