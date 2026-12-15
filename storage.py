from json import dump, load
from pathlib import Path


STORIES_FILE = Path(__file__).resolve().parent / "stories.json"


def save_to_file(data: list[dict]) -> None:
    """Save the data to a file called stories.json"""
    with STORIES_FILE.open("w", encoding="utf-8") as stories_file:
        dump(data, stories_file, indent=2, default=str)


def load_from_file() -> list[dict]:
    """Load the stories from a file called stories.json"""
    if not STORIES_FILE.exists():
        return []

    with STORIES_FILE.open("r", encoding="utf-8") as stories_file:
        return load(stories_file)
