class Zbiornik:
    def __init__(self, nazwa, pojemnosc=100.0, aktualna_ilosc=0.0 ):
        self.nazwa = nazwa
        self.pojemnosc = pojemnosc
        self.aktualna_ilosc = max(0.0, min(pojemnosc, aktualna_ilosc))
    def dodaj_ciecz(self,ilosc):
        wolne = self.pojemnosc - self.aktualna_ilosc
        dodano = min(ilosc, wolne)
        self.aktualna_ilosc += dodano
        return dodano
    def usun_ciecz(self,ilosc):
        usunieto = min(ilosc, self.aktualna_ilosc)
        self.aktualna_ilosc -= usunieto
        return usunieto
    def aktualny_poziom_napelnienia(self):
        if self.pojemnosc == 0: return 0.0
        return self.aktualna_ilosc/self.pojemnosc

    def czy_pusty(self): return self.aktualna_ilosc <= 0.1
    def czy_pelny(self): return self.aktualna_ilosc >= self.pojemnosc - 0.1
