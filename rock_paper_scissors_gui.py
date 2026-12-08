"""
Rock Paper Scissors GUI Game using Tkinter
Features:
- GUI interface with buttons for rock, paper, scissors
- Visual display of player and computer choices
- Score tracking
- Game result display
- Reset game functionality
"""

import tkinter as tk
from tkinter import ttk
import random
from enum import Enum

class Move(Enum):
    ROCK = 'Rock'
    PAPER = 'Paper'
    SCISSORS = 'Scissors'

class RockPaperScissorsGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors")
        self.root.geometry("500x600")
        self.root.configure(bg='#2c3e50')
        
        # Game state
        self.player_score = 0
        self.computer_score = 0
        self.rounds_played = 0
        
        # Style configuration
        self.setup_styles()
        
        # Create GUI elements
        self.create_widgets()
        
    def setup_styles(self):
        """Configure ttk styles for better appearance"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure button styles
        style.configure('Game.TButton',
                       font=('Arial', 14, 'bold'),
                       padding=10)
        
        style.configure('Reset.TButton',
                       font=('Arial', 12, 'bold'),
                       padding=5)
        
    def create_widgets(self):
        """Create and arrange all GUI widgets"""
        
        # Title
        title_label = tk.Label(self.root, 
                              text="🎮 Rock Paper Scissors 🎮",
                              font=('Arial', 24, 'bold'),
                              fg='#ecf0f1',
                              bg='#2c3e50')
        title_label.pack(pady=20)
        
        # Score frame
        score_frame = tk.Frame(self.root, bg='#2c3e50')
        score_frame.pack(pady=10)
        
        self.score_label = tk.Label(score_frame,
                                   text="Player: 0  |  Computer: 0  |  Rounds: 0",
                                   font=('Arial', 16, 'bold'),
                                   fg='#e74c3c',
                                   bg='#2c3e50')
        self.score_label.pack()
        
        # Game display frame
        game_frame = tk.Frame(self.root, bg='#34495e', relief='raised', bd=2)
        game_frame.pack(pady=20, padx=30, fill='x')
        
        # Player choice display
        player_frame = tk.Frame(game_frame, bg='#34495e')
        player_frame.pack(side='left', padx=20, pady=20, fill='both', expand=True)
        
        tk.Label(player_frame, text="Your Choice:",
                font=('Arial', 14, 'bold'),
                fg='#3498db',
                bg='#34495e').pack()
        
        self.player_choice_label = tk.Label(player_frame,
                                           text="❓",
                                           font=('Arial', 48),
                                           bg='#34495e')
        self.player_choice_label.pack(pady=10)
        
        # VS label
        vs_label = tk.Label(game_frame, text="VS",
                           font=('Arial', 20, 'bold'),
                           fg='#f39c12',
                           bg='#34495e')
        vs_label.pack(side='left', padx=10)
        
        # Computer choice display
        computer_frame = tk.Frame(game_frame, bg='#34495e')
        computer_frame.pack(side='right', padx=20, pady=20, fill='both', expand=True)
        
        tk.Label(computer_frame, text="Computer Choice:",
                font=('Arial', 14, 'bold'),
                fg='#e74c3c',
                bg='#34495e').pack()
        
        self.computer_choice_label = tk.Label(computer_frame,
                                             text="❓",
                                             font=('Arial', 48),
                                             bg='#34495e')
        self.computer_choice_label.pack(pady=10)
        
        # Result display
        self.result_label = tk.Label(self.root,
                                    text="Choose your move!",
                                    font=('Arial', 18, 'bold'),
                                    fg='#f1c40f',
                                    bg='#2c3e50')
        self.result_label.pack(pady=20)
        
        # Button frame
        button_frame = tk.Frame(self.root, bg='#2c3e50')
        button_frame.pack(pady=20)
        
        # Game buttons
        rock_btn = ttk.Button(button_frame,
                             text="🪨 Rock",
                             style='Game.TButton',
                             command=lambda: self.play_round(Move.ROCK))
        rock_btn.pack(side='left', padx=10)
        
        paper_btn = ttk.Button(button_frame,
                              text="📄 Paper",
                              style='Game.TButton',
                              command=lambda: self.play_round(Move.PAPER))
        paper_btn.pack(side='left', padx=10)
        
        scissors_btn = ttk.Button(button_frame,
                                 text="✂️ Scissors",
                                 style='Game.TButton',
                                 command=lambda: self.play_round(Move.SCISSORS))
        scissors_btn.pack(side='left', padx=10)
        
        # Reset button
        reset_btn = ttk.Button(self.root,
                              text="🔄 Reset Game",
                              style='Reset.TButton',
                              command=self.reset_game)
        reset_btn.pack(pady=20)
        
        # Instructions
        instructions = tk.Label(self.root,
                               text="Click a button to make your move!\nFirst to 10 wins or play as long as you want!",
                               font=('Arial', 11),
                               fg='#95a5a6',
                               bg='#2c3e50')
        instructions.pack(pady=10)
        
    def get_move_emoji(self, move):
        """Return emoji representation of a move"""
        emoji_map = {
            Move.ROCK: "🪨",
            Move.PAPER: "📄",
            Move.SCISSORS: "✂️"
        }
        return emoji_map[move]
        
    def get_winner(self, player_move, computer_move):
        """Determine the winner of a round"""
        if player_move == computer_move:
            return 'tie'
        elif ((player_move == Move.ROCK and computer_move == Move.SCISSORS) or
              (player_move == Move.PAPER and computer_move == Move.ROCK) or
              (player_move == Move.SCISSORS and computer_move == Move.PAPER)):
            return 'player'
        else:
            return 'computer'
            
    def play_round(self, player_move):
        """Play a single round of the game"""
        # Generate computer move
        computer_move = random.choice(list(Move))
        
        # Update display
        self.player_choice_label.config(text=self.get_move_emoji(player_move))
        self.computer_choice_label.config(text=self.get_move_emoji(computer_move))
        
        # Determine winner
        winner = self.get_winner(player_move, computer_move)
        self.rounds_played += 1
        
        # Update score and display result
        if winner == 'tie':
            self.result_label.config(text="🤝 It's a Tie!", fg='#f39c12')
        elif winner == 'player':
            self.player_score += 1
            self.result_label.config(text="🎉 You Win This Round!", fg='#27ae60')
        else:
            self.computer_score += 1
            self.result_label.config(text="🤖 Computer Wins This Round!", fg='#e74c3c')
            
        # Update score display
        self.update_score_display()
        
        # Check for game end (optional - can remove if you want endless play)
        if self.player_score == 10:
            self.result_label.config(text="🏆 CONGRATULATIONS! YOU WON THE GAME! 🏆", fg='#27ae60')
        elif self.computer_score == 10:
            self.result_label.config(text="💻 COMPUTER WINS THE GAME! 💻", fg='#e74c3c')
            
    def update_score_display(self):
        """Update the score display"""
        score_text = f"Player: {self.player_score}  |  Computer: {self.computer_score}  |  Rounds: {self.rounds_played}"
        self.score_label.config(text=score_text)
        
    def reset_game(self):
        """Reset the game to initial state"""
        self.player_score = 0
        self.computer_score = 0
        self.rounds_played = 0
        
        # Reset displays
        self.player_choice_label.config(text="❓")
        self.computer_choice_label.config(text="❓")
        self.result_label.config(text="Choose your move!", fg='#f1c40f')
        self.update_score_display()

def main():
    """Main function to run the GUI game"""
    root = tk.Tk()
    game = RockPaperScissorsGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()