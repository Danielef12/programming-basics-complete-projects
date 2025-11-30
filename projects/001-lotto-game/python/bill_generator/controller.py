import sys
from typing import List

from bill_generator.bill import Bill
from bill_generator.bill_generator import BillGenerator
from bill_generator.user_interface import UserInterface


class Controller:
    """Controller class to manage ticket generation and display."""

    def __init__(self):
        """Initializes the controller and the ticket generator."""
        self.bill_generator: BillGenerator = BillGenerator()
        self.bills: dict[int, Bill] = {}

    def how_many_bills(self) -> int:
        """Asks the user how many tickets to generate.

        Returns:
            int: Number of tickets to generate.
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

    def how_many_numbers_for_bills(self, min_required: int) -> int:
        """Asks the user how many numbers to generate for a ticket.

        Args:
            min_required (int): Minimum number of numbers required for the selected play.

        Returns:
            int: Number of numbers chosen by the user.
        """
        while True:
            try:
                if (
                    numbers := int(
                        input(
                            f"How many numbers would you like to generate? (min {min_required}): "
                        )
                    )
                ) >= min_required:
                    return numbers

                print(f"You must insert at least {min_required} numbers.")

            except ValueError:
                print("Invalid input, numbers only.")

    def create_bills(self) -> None:
        """Generates all tickets requested by the user."""
        numbers_of_bills: int = self.how_many_bills()

        for number in range(numbers_of_bills):
            print(f"Generating bill number {number + 1}...")
            giocata_name, min_numbers = self.bill_generator.giocata()

            numbers_in_bills: int = self.how_many_numbers_for_bills(min_numbers)
            ruota: str = self.bill_generator.get_ruota()
            numbers: List[int] = self.bill_generator.get_numbers(numbers_in_bills)
            bill: Bill = Bill(giocata_name, ruota, numbers)
            self.bills[number] = bill

    def print_bills(self):
        """Prints all generated tickets."""
        if not self.bills:
            print("No bills were generated.")
        for number, bill in enumerate(self.bills.values(), start=1):
            UserInterface.print_bill(number, bill.giocata, bill.ruota, bill.numbers)

    def run(self):
        """Runs the full program flow."""
        UserInterface.show_intro()
        UserInterface.show_description()
        self.create_bills()
        self.print_bills()
