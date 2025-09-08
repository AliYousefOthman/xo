from player import player
from board import board
from menu import menu
import os


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


class game:
    def __init__(self):
        self.players = [player(), player()]
        self.board = board()
        self.menu = menu()
        self.curr_player_idx = 0

    def start_game(self):
        choice = self.menu.display_main_menu()
        if choice == 1:
            self.setup_players()
            self.play_game()
        else:
            self.quit_game()

    def setup_players(self):
        for idx, p in enumerate(self.players, start=1):
            print(f"Player {idx}, enter your info")
            p.choose_name()
            p.choose_symbol()
            print('-' * 25)
            clear_screen()

    def play_game(self):
        self.board.display_board()
        while True:
            self.play_turn()
            if self.check_win():
                winner = self.players[self.curr_player_idx]
                print(f"{winner.name} wins!")
                self.board.display_board()
                choice = self.menu.display_endgame_menu()
                if choice == 1:
                    self.restart_game()
                else:
                    self.quit_game()
                    break
            elif self.check_draw():
                print("It's a draw!")
                self.board.display_board()
                choice = self.menu.display_endgame_menu()
                if choice == 1:
                    self.restart_game()
                else:
                    self.quit_game()
                    break

    def play_turn(self):
        current_player = self.players[self.curr_player_idx]
        while True:
            try:
                cell_choose = int(input(f"{current_player.name}, choose a cell (1-9): "))
                if 1 <= cell_choose <= 9:
                    if self.board.update_board(str(cell_choose), current_player.symbol):
                        break
                    else:
                        print("Cell already taken, try again.")
                else:
                    print("Number out of range. Choose from 1 to 9.")
            except ValueError:
                print("Invalid input. Please enter a number between 1 and 9.")

        clear_screen()
        self.board.display_board()
        self.switch_player()

    def switch_player(self):
        self.curr_player_idx = 1 - self.curr_player_idx

    def check_win(self):
        win_combs = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]
        for comb in win_combs:
            b = self.board.board
            if b[comb[0]] == b[comb[1]] == b[comb[2]] and not b[comb[0]].isdigit():
                return True
        return False

    def check_draw(self):
        return all(not cell.isdigit() for cell in self.board.board)

    def restart_game(self):
        self.board.reset_board()
        self.curr_player_idx = 0
        self.play_game()

    def quit_game(self):
        print("Thank you for playing!")


if __name__ == "__main__":
    g = game()
    g.start_game()
