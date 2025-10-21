import tkinter as tk
from tkinter import messagebox
import random

# ----------------------------
# Word List
# ----------------------------
WORDS = ["python", "developer", "program", "computer", "hangman"]

# ----------------------------
# Game Logic
# ----------------------------
class HangmanGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🎯 Hangman Game")
        self.root.geometry("600x500")
        self.root.config(bg="#1e1e2e")

        # Game variables
        self.word = random.choice(WORDS)
        self.guessed = ["_"] * len(self.word)
        self.attempts_left = 6
        self.guessed_letters = []

        # Title
        self.title_label = tk.Label(root, text="HANGMAN GAME", font=("Helvetica", 24, "bold"), bg="#1e1e2e", fg="#00ffae")
        self.title_label.pack(pady=20)

        # Word Display
        self.word_label = tk.Label(root, text=" ".join(self.guessed), font=("Courier", 30), bg="#1e1e2e", fg="white")
        self.word_label.pack(pady=20)

        # Attempts Label
        self.attempts_label = tk.Label(root, text=f"Attempts Left: {self.attempts_left}", font=("Helvetica", 16), bg="#1e1e2e", fg="#ff4b5c")
        self.attempts_label.pack(pady=10)

        # Entry + Button
        self.entry_frame = tk.Frame(root, bg="#1e1e2e")
        self.entry_frame.pack(pady=10)

        self.letter_entry = tk.Entry(self.entry_frame, font=("Helvetica", 18), width=5, justify="center")
        self.letter_entry.grid(row=0, column=0, padx=10)

        self.guess_button = tk.Button(self.entry_frame, text="Guess", font=("Helvetica", 14, "bold"), bg="#00ffae", fg="black", command=self.check_guess)
        self.guess_button.grid(row=0, column=1)

        # Guessed letters display
        self.guessed_label = tk.Label(root, text="Guessed Letters: ", font=("Helvetica", 14), bg="#1e1e2e", fg="white")
        self.guessed_label.pack(pady=10)

        # Restart Button
        self.restart_button = tk.Button(root, text="Restart Game", font=("Helvetica", 14, "bold"), bg="#3b82f6", fg="white", command=self.restart_game)
        self.restart_button.pack(pady=20)

    # ----------------------------
    # Check Guess
    # ----------------------------
    def check_guess(self):
        guess = self.letter_entry.get().lower()
        self.letter_entry.delete(0, tk.END)

        if len(guess) != 1 or not guess.isalpha():
            messagebox.showwarning("Invalid", "Please enter a single letter.")
            return

        if guess in self.guessed_letters:
            messagebox.showinfo("Already Guessed", f"You already guessed '{guess}'!")
            return

        self.guessed_letters.append(guess)
        self.guessed_label.config(text=f"Guessed Letters: {', '.join(self.guessed_letters)}")

        if guess in self.word:
            for i, letter in enumerate(self.word):
                if letter == guess:
                    self.guessed[i] = guess
            self.word_label.config(text=" ".join(self.guessed))
        else:
            self.attempts_left -= 1
            self.attempts_label.config(text=f"Attempts Left: {self.attempts_left}")

        self.check_game_status()

    # ----------------------------
    # Check Game Status
    # ----------------------------
    def check_game_status(self):
        if "_" not in self.guessed:
            messagebox.showinfo("🎉 You Win!", f"Congratulations! The word was '{self.word}'.")
            self.disable_input()
        elif self.attempts_left == 0:
            messagebox.showerror("💀 Game Over", f"You ran out of attempts!\nThe word was '{self.word}'.")
            self.disable_input()

    # ----------------------------
    # Disable inputs
    # ----------------------------
    def disable_input(self):
        self.letter_entry.config(state="disabled")
        self.guess_button.config(state="disabled")

    # ----------------------------
    # Restart Game
    # ----------------------------
    def restart_game(self):
        self.word = random.choice(WORDS)
        self.guessed = ["_"] * len(self.word)
        self.attempts_left = 6
        self.guessed_letters = []

        self.word_label.config(text=" ".join(self.guessed))
        self.attempts_label.config(text=f"Attempts Left: {self.attempts_left}")
        self.guessed_label.config(text="Guessed Letters: ")
        self.letter_entry.config(state="normal")
        self.guess_button.config(state="normal")


# ----------------------------
# Main Window
# ----------------------------
if __name__ == "__main__":
    root = tk.Tk()
    game = HangmanGame(root)
    root.mainloop()
