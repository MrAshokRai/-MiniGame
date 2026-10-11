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
        print("1. Play Tic Tac Toe")
        print("2. Play Rock Paper Scissors")
        print("3. Play Guess the Number!")
        print("0. Exit")
        print("\n=== Welcome! Please select a game ===")

        choice = input("Enter your choice of game").strip()

        if choice == '0':
            print("Thanks for playing! Goodbye!")
            break

        if choice not in games:
            print("Invalid choice. Please select a valid game.")
            continue