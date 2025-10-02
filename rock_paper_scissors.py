"""
Create a Rock Paper Scissors game where the player inputs their choice
and plays  against a computer that randomly selects its move, 
with the game showing who won each round.
Add a score counter that tracks player and computer wins, 
and allow the game to continue until the player types “quit”.
"""
import random
import tkinter as tk

class RockPaperScissorsGUI:
    def __init__(self, master):
        self.master = master
        master.title("Rock Paper Scissor Game")
        master.configure(bg="white")

        self.player_score = 0
        self.computer_score = 0
        self.ties = 0

        # Title
        self.title_label = tk.Label(
            master, text="Rock Paper Scissor", fg="blue",
            bg="white", font=("Arial", 22, "bold")
        )
        self.title_label.pack(pady=(10, 5))

        # Scoreboard row
        score_frame = tk.Frame(master, bg="white")
        score_frame.pack(pady=(0, 5))
        self.player_label = tk.Label(score_frame, text="Player", font=("Arial", 12), bg="white")
        self.player_label.grid(row=0, column=0, padx=20)
        self.vs_label = tk.Label(score_frame, text="vs", font=("Arial", 12, "bold"), bg="white")
        self.vs_label.grid(row=0, column=1, padx=10)
        self.computer_label = tk.Label(score_frame, text="Computer", font=("Arial", 12), bg="white")
        self.computer_label.grid(row=0, column=2, padx=20)

        # Result display box
        self.result_entry = tk.Entry(master, font=("Arial", 14), justify="center", state="readonly", width=28)
        self.result_entry.pack(pady=5)

        # Buttons row
        button_frame = tk.Frame(master, bg="white")
        button_frame.pack(pady=5)
        self.rock_button = tk.Button(button_frame, text="Rock", width=10, command=lambda: self.play("rock"))
        self.rock_button.grid(row=0, column=0, padx=5)
        self.paper_button = tk.Button(button_frame, text="Paper", width=10, command=lambda: self.play("paper"))
        self.paper_button.grid(row=0, column=1, padx=5)
        self.scissors_button = tk.Button(button_frame, text="Scissor", width=10, command=lambda: self.play("scissors"))
        self.scissors_button.grid(row=0, column=2, padx=5)

        # Reset button
        self.reset_button = tk.Button(
            master, text="Reset Game", width=18,
            bg="black", fg="red", font=("Arial", 11, "bold"),
            command=self.reset_game
        )
        self.reset_button.pack(pady=10)

        # Scoreboard
        self.score_label = tk.Label(
            master,
            text="Player: 0  Computer: 0  Ties: 0",
            font=("Arial", 12), bg="white"
        )
        self.score_label.pack(pady=(0, 10))

    def play(self, player_choice):
        choices = ["rock", "paper", "scissors"]
        computer_choice = random.choice(choices)

        if player_choice == computer_choice:
            result = f"Tie! Both chose {player_choice.capitalize()}."
            self.ties += 1
        elif (
            (player_choice == "rock" and computer_choice == "scissors") or
            (player_choice == "paper" and computer_choice == "rock") or
            (player_choice == "scissors" and computer_choice == "paper")
        ):
            result = f"You win! {player_choice.capitalize()} beats {computer_choice.capitalize()}."
            self.player_score += 1
        else:
            result = f"Computer wins! {computer_choice.capitalize()} beats {player_choice.capitalize()}."
            self.computer_score += 1

        self.result_entry.config(state="normal")
        self.result_entry.delete(0, tk.END)
        self.result_entry.insert(0, result)
        self.result_entry.config(state="readonly")

        self.score_label.config(
            text=f"Player: {self.player_score}  Computer: {self.computer_score}  Ties: {self.ties}"
        )
        self.score_label.update_idletasks()

    def reset_game(self):
        self.player_score = 0
        self.computer_score = 0
        self.ties = 0
        self.result_entry.config(state="normal")
        self.result_entry.delete(0, tk.END)
        self.result_entry.config(state="readonly")
        self.score_label.config(
            text="Player: 0  Computer: 0  Ties: 0"
        )
        self.score_label.update_idletasks()

if __name__ == "__main__":
    root = tk.Tk()
    game = RockPaperScissorsGUI(root)
    root.mainloop()

