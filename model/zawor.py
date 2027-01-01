class Zawor:
    def __init__(self, nazwa):
        self.nazwa=nazwa
        self.otwarty=False
    def otworz(self):
        self.otwarty = True
    def zamknij(self):
        self.otwarty = False
    def przelacz(self):
        self.otwarty = not self.otwarty