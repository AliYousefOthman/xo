class player:
    def __init__(self):
        self.name = ''
        self.symbol = ''
    def choose_name(self):
        while True:
            name = input("Enter your name (letters only) : ")
            if name.isalpha():
                self.name = name
                break
            print("letters only")
    def choose_symbol(self):
        while True:
            symbol = input("{}, enter your symbol (one letter only) : ".format(self.name))
            if symbol.isalpha() and len(symbol) == 1:
                self.symbol = symbol.upper()
                break
            print("one letter only")