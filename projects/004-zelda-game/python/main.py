from zelda_game.game import Game


def main() -> None:
    """Entry point of the Zelda game application."""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()