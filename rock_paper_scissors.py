"""
Create a Rock Paper Scissors game where the player inputs their choice
and plays  against a computer that randomly selects its move, 
with the game showing who won each round.
Add a score counter that tracks player and computer wins, 
and allow the game to continue until the player types “quit”.
"""
import random 
import sys
from enum import Enum
from collections import defaultdict
from typing import Tuple
from colorama import Fore, Style, init
init(autoreset=True)
class Move(Enum):
    ROCK = 'rock'
    PAPER = 'paper'
    SCISSORS = 'scissors'
    @staticmethod
    def from_string(s: str):
        s = s.lower()
        if s in ('rock', 'r'):
            return Move.ROCK
        elif s in ('paper', 'p'):
            return Move.PAPER
        elif s in ('scissors', 's'):
            return Move.SCISSORS
        else:
            raise ValueError(f"Invalid move: {s}")
def get_winner(player_move: Move, computer_move: Move) -> str:
    if player_move == computer_move:
        return 'tie'
    elif (player_move == Move.ROCK and computer_move == Move.SCISSORS) or \
         (player_move == Move.PAPER and computer_move == Move.ROCK) or \
         (player_move == Move.SCISSORS and computer_move == Move.PAPER):
        return 'player'
    else:
        return 'computer'  
def print_colored(text: str, color: str):
    color_map = {
        'red': Fore.RED,
        'green': Fore.GREEN,
        'yellow': Fore.YELLOW,
        'blue': Fore.BLUE,
        'magenta': Fore.MAGENTA,
        'cyan': Fore.CYAN,
        'white': Fore.WHITE
    }
    print(color_map.get(color, Fore.WHITE) + text + Style.RESET_ALL)
def main():
    print_colored("Welcome to Rock, Paper, Scissors!", 'cyan')
    print_colored("Type 'rock', 'paper', or 'scissors' to play. Type 'quit' to exit.", 'cyan')
    score = defaultdict(int)
    while True:
        player_input = input("Your move (rock/r, paper/p, scissors/s): ").strip().lower()
        if player_input == 'quit':
            print_colored("Thanks for playing!", 'cyan')
            break
        try:
            player_move = Move.from_string(player_input)
        except ValueError as e:
            print_colored(str(e), 'red')
            continue
        computer_move = random.choice(list(Move))
        print_colored(f"Computer chose: {computer_move.value}", 'yellow')
        winner = get_winner(player_move, computer_move)
        if winner == 'tie':
            print_colored("It's a tie!", 'blue')
        elif winner == 'player':
            print_colored("You win this round!", 'green')
            score['player'] += 1
        else:
            print_colored("Computer wins this round!", 'red')
            score['computer'] += 1
        print_colored(f"Score - You: {score['player']} | Computer: {score['computer']}", 'magenta')
if __name__ == "__main__":
    main()