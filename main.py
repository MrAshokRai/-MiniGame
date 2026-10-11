import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Menu options
games = { 
    "1" : ("Game 1: Tic Tac Toe", "tic_tac_toe.py"),
    "2" : ("Game 2: Rock Paper Scissors", "rock_paper_scissors.py"),
    "3" : ("Game 3: Guess the Number!", "number_guessing.py")
}

def main():
    while True:
        print("\n=== Mini Game ===")
        print("\n1. Play Tic Tac Toe")
        print("\n2. Play Rock Paper Scissors")
        print("\n3. Play Guess the Number!")
        print("\n0. Exit")
        print("\n=== Welcome! Please select a game ===")

        choice = input("\nEnter your choice of game\n").strip()

        if choice == '0':
            print("\nThanks for playing! Goodbye!")
            break

        if choice not in games:
            print("\nInvalid choice. Please select a valid game.")
            continue

        # Get the selected game's name and filename
        game_name, game_file = games[choice]
        game_path = BASE_DIR / game_file

        # Check whether the game file exists
        if not game_path.exists():
            print(f"\nError: {game_name} file '{game_file}' not found.")
            continue

        # Launch the selected game
        print(f"Launching {game_name}...\n")

        try:
            subprocess.run(
                [sys.executable, str(game_path)],
                check=False
            )
        except OSError as e:
            print(f"\nError Launching the game: {e}")

        print(f"\n{game_name} has ended. Returning to the main menu.")

# Run the main menu

if __name__ == "__main__":
    main()