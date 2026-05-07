from math import comb

from bill_generator.bill import Bill
from bill_generator.winning_bill import WinningBill
from bill_generator.rules import Giocate


class CalculateWinPrize:
    """Calculates the payout of a winning Lotto ticket.

        This class computes the prize amount based on:

        - the player's bet (`puntata`)

        - the type of bet (`giocata`)

        - the number of played numbers

        - the winning combinations generated

        Attributes:

            bill (Bill): The player's ticket containing played numbers and bet amount.

            winning_bill (WinningBill): Object containing the extracted winning numbers.

            quota (int): Prize multiplier associated with the selected giocata.

            min_number (int): Minimum number of matching numbers required to win.

            num_wins (int): Number of winning combinations generated from extracted numbers.

            payout (float): Final calculated payout rounded to two decimals.

        """
    def __init__(self, bill:Bill, winning_bill:WinningBill):
        """Initializes the payout calculator.

                Loads the rules associated with the selected giocata and

                immediately calculates the payout.

                Args:

                    bill (Bill): The player's ticket.

                    winning_bill (WinningBill): The extracted winning ticket.

                """
        self.bill = bill
        self.winning_bill = winning_bill

        giocate_rules = Giocate("giocate.txt").get_giocata()
        self.quota: int = giocate_rules[bill.giocata]["quota"]
        self.min_number: int = giocate_rules[bill.giocata]["min_number"]
        self.num_wins: int = comb(len(winning_bill.winning_numbers), self.min_number)
        self.payout = self._calculate()

    def _calculate(self):
        """Calculates the final payout for the ticket.

                The payout formula is based on:

                - the player's bet amount

                - the giocata quota

                - the number of winning combinations

                - the total possible combinations from played numbers

                Returns:

                    float: The calculated payout rounded to two decimal places.

                """

        num_played = len(self.bill.numbers)

        combinations = comb(num_played, self.min_number)

        payout = (self.bill.puntata * self.quota * self.num_wins)/combinations
        return round(payout, 2)


