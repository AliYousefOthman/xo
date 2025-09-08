class board:
    def __init__(self):
        self.board = [str(i) for i in range(1,10)]
    def display_board(self):
        for i in range(0,9,3):
            print("|".join(self.board[i:i+3]))
            if i < 6:
                print("-"*5)
    def update_board(self,idx,sym):
        if idx.isdigit():
            idx = int(idx)
            if self.board[idx-1] == str(idx):
                self.board[idx-1] = sym
                return True
            else:
                print("Wrong location!")
                return False
    def reset_board(self):
        self.board = [str(i) for i in range(1,10)]
