class Bill:
    """Represents a single Lotto ticket.

    Attributes:
    giocata (str): Type of bet (ambata, ambo, etc.).
    ruota (str): Wheel on which the game is played.
    numbers (List[int]): Numbers generated for the ticket.
    """

    def __init__(self, giocata: str, ruota: str, numbers: list[int], puntata: float = 0.5):
        """Initializes a Lotto bet slip.

        Args:
        giocata (str): Type of bet.
        ruota (str): Selected wheel.
        numbers (List[int]): List of generated numbers.
        """
        self.giocata = giocata
        self.ruota = ruota
        self.numbers = numbers
        self.puntata = puntata

    def __str__(self):
        """Returns a textual representation of the ticket.

        Returns:
            str: String containing the type of giocata, numbers, and ruota.
        """
        return f"{self.giocata} {self.ruota} {self.numbers} {self.puntata} "
