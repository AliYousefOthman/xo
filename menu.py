class menu:
    def display_main_menu(self):
        c = 1
        while True:
            print("Welcome to xoxo game")
            print("1. start game")
            print("2. quit game")
            choice = int(input("Enter your choice (1 or 2) : "))
            if choice == 1 or choice == 2:
                c = choice
                return c
            print("enter 1 or 2 only")
    def display_endgame_menu(self):
        c = 1
        while True:
            print("1. restart game")
            print("2. quit game")
            choice = int(input("Enter your choice (1 or 2) : "))
            if choice == 1 or choice == 2:
                c = choice
                return c
            print("enter 1 or 2 only")