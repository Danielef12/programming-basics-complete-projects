from bill_generator.extraction import Extraction
from bill_generator.bill import Bill


class WinningBill:
    """Represents the evaluation of a Lotto ticket against extraction results.

        This class is responsible for checking whether a given ticket (`Bill`)

        is a winning one based on the extracted numbers.

        """
    GIOCATE_RULES = {
        "Ambata": 1,
        "Ambo": 2,
        "Terno": 3,
        "Quaterna": 4,
        "Cinquina": 5,
    }

    def __init__(self, bill: Bill, extractions: Extraction):
        """Initializes a WinningBill instance.

                Args:

                    bill (Bill): The Lotto ticket to evaluate.

                    extractions (Extraction): A dictionary-like object containing

                        extracted numbers for each wheel.

                """
        self.bill = bill
        self.extractions = extractions
        self.winning_numbers = []

    def retrieve_winning_bill(self) -> bool:
        """Determines whether the ticket is a winning one.

                The method checks the extracted numbers against the numbers in the

                ticket. If the ticket is played on all wheels ("Tutte"), it compares

                against every wheel. Otherwise, it checks only the selected wheel.

                Returns:

                    bool: True if the number of matching numbers satisfies the rule

                    for the selected type of bet (giocata), False otherwise.

                """
        ruota = self.bill.ruota

        if ruota == "Tutte":
            for extracted_numbers in self.extractions.values():
                self._compare_numbers(extracted_numbers)
        else:
            extracted_numbers = self.extractions.get(ruota, [])
            self._compare_numbers(extracted_numbers)

        required = self.GIOCATE_RULES[self.bill.giocata]
        return len(self.winning_numbers) >= required

    def _compare_numbers(self, extracted_numbers: list[int]):
        """Compares ticket numbers with extracted numbers.

        Adds matching numbers to the `winning_numbers` list, avoiding duplicates.

        Args:

            extracted_numbers (list[int]): List of numbers extracted for a

            specific wheel.

                """
        for number in self.bill.numbers:
            if number in extracted_numbers and number not in self.winning_numbers:
                self.winning_numbers.append(number)
