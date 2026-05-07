import sys
from typing import List, Any

from bill_generator.bill import Bill
from bill_generator.billGenerator import BillGenerator
from bill_generator.user_interface import UserInterface
from bill_generator.extraction import Extraction
from bill_generator.winning_bill import WinningBill
from bill_generator.calculate_win_prize import CalculateWinPrize


class Controller:
    """Coordinates the application flow for Lotto ticket generation.

    This class handles user interaction, ticket creation, number extraction,
    and evaluation of winning tickets.

    Attributes:
        bill_generator (BillGenerator): Service used to generate ticket data.
        extraction (Extraction): Service used to generate Lotto extractions.
        winning_bill (WinningBill): Class used to evaluate tickets.
        bills (dict[int, Bill]): Collection of generated tickets indexed by ID.
    """

    def __init__(self, bill_generator, extraction, winning_bill):
        """Initializes the controller.

        Args:
            bill_generator (BillGenerator): Instance responsible for generating tickets.
            extraction (Extraction): Instance responsible for generating extractions.
            winning_bill (WinningBill): Class used to evaluate winning tickets.
        """
        self.winning_bill = winning_bill
        self.extraction = extraction
        self.bill_generator = bill_generator
        self.bills: dict[int, Bill] = {}

    def how_many_bills(self) -> int:
        """Prompts the user to choose how many tickets to generate.

        The user can select a number between 1 and 5, or 0 to exit.

        Returns:
            int: Number of tickets to generate.

        Raises:
            SystemExit: If the user chooses to exit (input = 0).
        """
        while True:
            try:
                if (
                    num_bills := int(
                        input(
                            "How many bills would you like to generate? (1–5, 0 to exit): "
                        )
                    )
                ) == 0:
                    sys.exit("Thank you for using this program")

                if 1 <= num_bills <= 5:
                    return num_bills

                print("Invalid choice. Please select a number between 1 and 5.")

            except ValueError:
                print("Invalid input, insert only numbers.")

    def how_many_numbers_for_bills(
        self, min_required: int, max_required: int = 10
    ) -> int:
        """Prompts the user to choose how many numbers to include in a ticket.

        The number must be within the allowed range defined by the selected
        bet type (giocata).

        Args:
            min_required (int): Minimum number of numbers required.
            max_required (int, optional): Maximum allowed numbers. Defaults to 10.

        Returns:
            int: Number of numbers selected by the user.
        """
        while True:
            try:
                if (
                    numbers := int(
                        input(
                            f"How many numbers would you like to generate? (min {min_required}, max {max_required}): "
                        )
                    )
                ) >= min_required and numbers <= max_required:
                    return numbers

                print(
                    f"You must insert a number between {min_required} and {max_required}."
                )

            except ValueError:
                print("Invalid input, numbers only.")

    def create_bills(self) -> None:
        """Generates all tickets requested by the user.

        For each ticket, the user selects:
        - bet type (giocata)
        - number of values
        - wheel (ruota)
        - bet (puntata)

        The generated tickets are stored in `self.bills`.
        """
        numbers_of_bills: int = self.how_many_bills()

        for number in range(numbers_of_bills):
            print(f"Generating bill number {number + 1}...")
            giocata_name, min_numbers = self.bill_generator.giocata()

            numbers_in_bills: int = self.how_many_numbers_for_bills(min_numbers)
            ruota: str = self.bill_generator.get_ruota()
            numbers: List[int] = self.bill_generator.get_numbers(numbers_in_bills)
            puntata: float = self.bill_generator.puntata()
            bill: Bill = Bill(giocata_name, ruota, numbers, puntata)
            self.bills[number] = bill

    def print_bills(self) -> None:
        """Prints all generated tickets.

        If no tickets were generated, a message is displayed.
        """
        if not self.bills:
            print("No bills were generated.")
            return

        for number, bill in enumerate(self.bills.values(), start=1):
            UserInterface.print_bill(
                number, bill.giocata, bill.ruota, bill.numbers, bill.puntata
            )

    def control_winning_bill(self) -> list[dict]:
        """Evaluates all tickets against the extraction results.

        Returns:
            list[dict]: A list of dictionaries containing:
                - index (int): Ticket index
                - bill (Bill): The ticket object
                - is_winner (bool): Whether the ticket is winning
                - winning_numbers (list[int]): Matching numbers (if any)
                - payout (float): Payout of the ticket
        """
        results = []

        for index, bill in self.bills.items():
            winning_bill = WinningBill(bill, self.extraction.extractions)
            is_winner = winning_bill.retrieve_winning_bill()

            payout:float = 0.0
            if is_winner:
                payout = CalculateWinPrize(bill, winning_bill).payout


            results.append(
                {
                    "index": index,
                    "bill": bill,
                    "is_winner": is_winner,
                    "winning_numbers": (
                        winning_bill.winning_numbers if is_winner else []
                    ),
                    "payout": payout,
                }
            )

        return results

    def run(self) -> None:
        """Executes the full application workflow.

        The flow includes:
        - showing introduction and description
        - generating tickets
        - displaying tickets
        - generating and displaying extractions
        - evaluating and displaying winning tickets
        """
        UserInterface.show_intro()
        UserInterface.show_description()
        self.create_bills()
        self.print_bills()
        self.extraction.start_extraction()
        self.extraction.print_extractions()
        results = self.control_winning_bill()
        UserInterface.print_winning_bill(results)