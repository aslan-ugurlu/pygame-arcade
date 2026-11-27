"""Pick a game from the collection and run it.

Usage:
    python main.py            # interactive menu
    python main.py pacman     # start a game directly
"""
import subprocess
import sys
from pathlib import Path

GAMES_DIR = Path(__file__).resolve().parent / "games"

GAMES = {
    "escape_the_accident": "Escape The Accident",
    "balloon_shooting": "Balloon Shooting",
    "pacman": "Pac-Man",
    "dino_runner": "Dino Runner",
    "ice_tower": "Ice Tower",
    "doodle": "Doodle",
    "space_game": "Space Game",
    "fisher_man": "Fisher Man",
}


def run(key: str) -> int:
    # Games load their assets with relative paths, so run them from games/.
    return subprocess.call([sys.executable, f"{key}.py"], cwd=GAMES_DIR)


def menu() -> str | None:
    keys = list(GAMES)
    print("\nPyGame Arcade\n")
    for i, key in enumerate(keys, 1):
        print(f"  {i}. {GAMES[key]}")
    choice = input("\nPick a game (number, Enter to quit): ").strip()
    if not choice:
        return None
    if choice.isdigit() and 1 <= int(choice) <= len(keys):
        return keys[int(choice) - 1]
    print("Invalid choice.")
    return menu()


def main() -> int:
    if len(sys.argv) > 1:
        key = sys.argv[1].removesuffix(".py")
        if key not in GAMES:
            print(f"Unknown game '{key}'. Options: {', '.join(GAMES)}")
            return 1
        return run(key)
    key = menu()
    return run(key) if key else 0


if __name__ == "__main__":
    sys.exit(main())
