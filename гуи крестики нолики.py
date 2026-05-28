import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Крестики-нолики")
        self.window.configure(bg="black")  # Чёрный фон окна
        self.window.resizable(False, False)

        # Игровое состояние
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.current_player = "X"
        self.game_over = False

        # Цвета
        self.color_x = "red"      # крестик красный
        self.color_o = "deep sky blue"  # нолик синий
        self.bg_color = "black"
        self.btn_bg = "gray10"    # тёмно-серый для кнопок, чтобы отличались от фона

        # Статусная строка
        self.status_label = tk.Label(
            self.window,
            text=f"Ход игрока X",
            font=("Helvetica", 16, "bold"),
            fg="white",
            bg="black"
        )
        self.status_label.grid(row=3, column=0, columnspan=3, pady=15)

        # Создание игрового поля
        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        for i in range(3):
            for j in range(3):
                btn = tk.Button(
                    self.window,
                    text="",
                    font=("Helvetica", 40, "bold"),
                    width=4,
                    height=2,
                    bg=self.btn_bg,
                    fg="white",          # временный цвет, будет меняться при нажатии
                    activebackground="#FF3333",
                    relief="raised",
                    bd=3,
                    command=lambda row=i, col=j: self.on_click(row, col)
                )
                btn.grid(row=i, column=j, padx=5, pady=5)
                self.buttons[i][j] = btn

        # Кнопка новой игры
        self.new_game_btn = tk.Button(
            self.window,
            text="Новая игра",
            font=("Helvetica", 12, "bold"),
            fg="black",
            padx=10,
            pady=5,
            command=self.reset_game
        )
        self.new_game_btn.grid(row=4, column=0, columnspan=3, pady=10)

        self.window.mainloop()

    def on_click(self, row, col):
        if self.game_over:
            return
        if self.board[row][col] != "":
            return

        # Установка символа и цвета
        self.board[row][col] = self.current_player
        btn = self.buttons[row][col]
        btn.config(
            text=self.current_player,
            fg=self.color_x if self.current_player == "X" else self.color_o
        )
        btn.config(state="disabled")  # блокируем кнопку

        # Проверка результата
        winner = self.check_winner()
        if winner:
            self.game_over = True
            color_winner = self.color_x if winner == "X" else self.color_o
            messagebox.showinfo("Игра окончена", f"Победил игрок {winner}!")
            self.status_label.config(text=f"Победил {winner}!", fg=color_winner)
            self.disable_all_buttons()
        elif self.is_draw():
            self.game_over = True
            messagebox.showinfo("Игра окончена", "Ничья!")
            self.status_label.config(text="Ничья!", fg="yellow")
        else:
            # Смена игрока
            self.current_player = "O" if self.current_player == "X" else "X"
            self.status_label.config(
                text=f"Ход игрока {self.current_player}",
                fg=self.color_x if self.current_player == "X" else self.color_o
            )

    def check_winner(self):
        for i in range(3):
            if self.board[i][0] == self.board[i][1] == self.board[i][2] != "":
                return self.board[i][0]
            if self.board[0][i] == self.board[1][i] == self.board[2][i] != "":
                return self.board[0][i]
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != "":
            return self.board[0][0]
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != "":
            return self.board[0][2]
        return None

    def is_draw(self):
        for row in self.board:
            if "" in row:
                return False
        return True

    def disable_all_buttons(self):
        for i in range(3):
            for j in range(3):
                self.buttons[i][j].config(state="disabled")

    def enable_all_buttons(self):
        for i in range(3):
            for j in range(3):
                self.buttons[i][j].config(text="", state="normal", fg="white")

    def reset_game(self):
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.current_player = "X"
        self.game_over = False
        self.enable_all_buttons()
        self.status_label.config(text="Ход игрока X", fg=self.color_x)


if __name__ == "__main__":
    TicTacToe()