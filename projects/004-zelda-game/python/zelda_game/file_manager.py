import json



def read_text_file(filename: str) -> str | None:
    """Reads and returns the content of a text file."""

    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()

    except FileNotFoundError:
        print(f"File not found: {filename}")
        return None


def load_game_data(filename: str) -> dict | None:
    """Loads and returns JSON data from a file."""

    try:
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        print(f"File not found: {filename}")
        return None

    except json.JSONDecodeError:
        print(f"Invalid JSON format in file: {filename}")
        return None

