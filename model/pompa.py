class Pompa:
    def __init__(self, nazwa, wydajnosc = 1.5 ):
        self.nazwa = nazwa
        self.wydajnosc = wydajnosc
        self.wlaczona = False
    def wlacz(self):
        self.wlaczona = True
    def wylacz(self):
        self.wlaczona = False
    def przelacz(self):
        self.wlaczona = not self.wlaczona
