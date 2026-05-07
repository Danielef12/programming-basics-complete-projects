from typing import List


class UserInterface:
    """Handles displaying tickets on screen."""

    def show_intro():
        print("Welcome to Lotto Bill Generator")

    def show_description():
        print("With this software you can generate betting slips for the 'Lotto game'")
        print(
            "\nDISCLAIMER: There is no scientific proof of the correlation between the tickets generated and the probability of winning.\n"
        )

    @staticmethod
    def print_bill(
        bill_number: int, giocata: str, ruota: str, numbers: List[int], puntata: str
    ) -> None:
        """Prints a ticket in a dynamic centered table.

        Args:
            puntata:
            bill_number (int): Number of the generated ticket.
            giocata (str): Type of play.
            ruota (str): Selected wheel.
            numbers (List[int]): Generated numbers for the ticket.
            puntata (str): Bet originally in float format but converted in string format.
        """
        numbers_str: str = "  ".join(str(n) for n in numbers)
        headers: List[str] = ["Bill", "Giocata", "Ruota", "Generate Numbers", "Puntata"]
        row: List[str] = [f"Bill {bill_number}", giocata, ruota, numbers_str, str(puntata)]

        col_widths: List[int] = [
            max(len(headers[i]), len(str(row[i]))) + 2 for i in range(len(headers))
        ]

        def make_line(left: str, fill: str, sep: str, right: str) -> str:
            return left + sep.join(fill * w for w in col_widths) + right

        def center_text(text: str, width: int) -> str:
            return text.center(width)

        def make_row(items: List[str]) -> str:
            cells: List[str] = [
                center_text(items[i], col_widths[i]) for i in range(len(items))
            ]
            return "║" + "║".join(cells) + "║"

        top: str = make_line("╔", "═", "╦", "╗")
        sep: str = make_line("╠", "═", "╬", "╣")
        bottom: str = make_line("╚", "═", "╩", "╝")

        bill: str = f"""


        {top}
        {make_row(headers)}
        {sep}
        {make_row(row)}
        {bottom}

        """
        print(bill)

    @staticmethod
    def print_winning_bill(results: list[dict]) -> None:
        """Prints winning check results for all bills"""
        print("\nChecking Winning Bills Numbers...\n")

        for r in results:
            index, bill =r["index"], r["bill"]
            if r["is_winner"]:
                print(
                    f"Bill {index + 1} WINNER!"
                    f"\nGiocata: {bill.giocata}"
                    f"\nRuota: {bill.ruota}"
                    f"\nNumbers played: {bill.numbers}"
                    f"\nWinning numbers: {r['winning_numbers']}\n"
                    f"\nPayout: {r['payout']:.2f}€\n"
                )
            else:
                print(f"Bill {index + 1} not winning.\n")
