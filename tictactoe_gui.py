import tkinter as tk
import tkinter.font as tkfont
from board import Board
from player import MiniMax

CELL_NAMES = ['A1', 'B1', 'C1',
              'A2', 'B2', 'C2',
              'A3', 'B3', 'C3']

class TicTacToeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe vs MiniMax")

        # Let the main window expand the board area
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        self.board = Board()
        self.player_sign = 'X'
        self.ai_sign = 'O'
        self.ai = MiniMax("MiniMax Bot", self.ai_sign, self.board)

        # Shared, resizable font for the cell text
        self.cell_font = tkfont.Font(family='Arial', size=24)

        # A dedicated frame for the 3x3 board that can grow with the window
        self.board_frame = tk.Frame(self.root)
        self.board_frame.grid(row=0, column=0, sticky="nsew")

        # Make rows/cols uniform so one tile can't stretch the grid
        for i in range(3):
            self.board_frame.grid_rowconfigure(i, weight=1, uniform="board")
            self.board_frame.grid_columnconfigure(i, weight=1, uniform="board")

        self.board_frame.bind("<Configure>", self._on_resize)

        self.buttons = []
        self.create_board()

        self.status = tk.Label(self.root, text="Your Turn (X)", font=('Arial', 14))
        self.status.grid(row=1, column=0, sticky="ew", pady=10)

        self.play_again_button = tk.Button(self.root, text="Play Again", font=('Arial', 12),
                                           command=self.reset_game)
        self.play_again_button.grid(row=2, column=0, pady=5)
        self.play_again_button.grid_remove()  # hide by default

    def create_board(self):
        for i in range(3):
            for j in range(3):
                index = i * 3 + j
                btn = tk.Button(
                    self.board_frame,
                    text="",                 # empty text prevents weird sizing
                    font=self.cell_font,
                    relief="raised",
                )
                btn.configure(command=lambda idx=index: self.player_move(idx))
                btn.grid(row=i, column=j, sticky="nsew", padx=1, pady=1)
                self.buttons.append(btn)

    def _on_resize(self, event):
        """Dynamically scale the X/O font so it stays proportional to the cell size."""
        cell_side = min(event.width // 3, event.height // 3)
        new_size = max(10, int(cell_side * 0.45))
        if self.cell_font.cget("size") != new_size:
            self.cell_font.configure(size=new_size)

    def player_move(self, index):
        cell = CELL_NAMES[index]
        if not self.board.isempty(cell) or self.board.isdone():
            return

        self.board.set(cell, self.player_sign)
        self.buttons[index]['text'] = self.player_sign
        self.buttons[index]['state'] = 'disabled'

        if self.check_game_over():
            return

        self.status['text'] = "MiniMax Bot's Turn (O)"
        self.root.after(500, self.ai_move)  # delay to simulate thinking

    def ai_move(self):
        if self.board.isdone():
            return

        ai_cell = self.ai.choose(self.board)
        if isinstance(ai_cell, str):
            cell = ai_cell
        else:
            for c in CELL_NAMES:
                if self.board.isempty(c):
                    cell = c
                    break

        index = CELL_NAMES.index(cell)
        self.buttons[index]['text'] = self.ai_sign
        self.buttons[index]['state'] = 'disabled'

        if self.check_game_over():
            return

        self.status['text'] = "Your Turn (X)"

    def check_game_over(self):
        if self.board.isdone():
            winner = self.board.get_winner()
            if winner == self.player_sign:
                self.status['text'] = "You Win!"
            elif winner == self.ai_sign:
                self.status['text'] = "MiniMax Wins!"
            else:
                self.status['text'] = "It's a Tie!"

            for btn in self.buttons:
                btn['state'] = 'disabled'

            self.play_again_button.grid()  # show after any game end
            return True
        return False

    def reset_game(self):
        self.board = Board()
        self.ai = MiniMax("MiniMax Bot", self.ai_sign, self.board)
        for btn in self.buttons:
            btn['text'] = ''
            btn['state'] = 'normal'
        self.status['text'] = "Your Turn (X)"
        self.play_again_button.grid_remove()

if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("600x650")  # <<< initial window size
    app = TicTacToeGUI(root)
    root.mainloop()
