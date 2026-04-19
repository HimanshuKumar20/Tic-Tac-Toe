# gui.py

import tkinter as tk
from minimax import best_move, check_winner


class TicTacToeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe - Minimax AI")
        self.root.geometry("300x350")

        self.board = [""] * 9
        self.buttons = []

        self.create_widgets()

    def create_widgets(self):
        for i in range(9):
            btn = tk.Button(self.root, text="", width=8, height=3,
                            font=("Arial", 14),
                            command=lambda i=i: self.on_click(i))
            btn.grid(row=i//3, column=i%3)
            self.buttons.append(btn)

        self.result_label = tk.Label(self.root, text="", font=("Arial", 12))
        self.result_label.grid(row=3, column=0, columnspan=3)

        reset_btn = tk.Button(self.root, text="Restart", command=self.reset_game)
        reset_btn.grid(row=4, column=0, columnspan=3, pady=10)

    def on_click(self, i):
        if self.board[i] == "" and check_winner(self.board) is None:
            # Player move
            self.board[i] = "X"
            self.buttons[i].config(text="X")

            result = check_winner(self.board)
            if result:
                self.show_result(result)
                return

            # AI move
            ai_move = best_move(self.board)
            if ai_move != -1:
                self.board[ai_move] = "O"
                self.buttons[ai_move].config(text="O")

            result = check_winner(self.board)
            if result:
                self.show_result(result)

    def show_result(self, result):
        self.result_label.config(text=f"Result: {result}")
        self.disable_buttons()

    def disable_buttons(self):
        for btn in self.buttons:
            btn.config(state="disabled")

    def reset_game(self):
        self.board = [""] * 9
        self.result_label.config(text="")
        for btn in self.buttons:
            btn.config(text="", state="normal")