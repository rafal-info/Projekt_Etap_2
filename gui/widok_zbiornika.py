
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QPen
from gui.element_graficzny_klasa_bazowa import ElementGraficzny
class WidokZbiornika(ElementGraficzny):
    def __init__(self, zbiornik, x, y, width=100, height=140, kolor_cieczy=QColor(0, 120, 255, 200)):
        super().__init__(x, y)
        self.height = height
        self.zbiornik = zbiornik
        self.width = width
        self.kolor_cieczy = kolor_cieczy
    def punkt_gora_srodek(self): return self.x + self.width/2, self.y
    def punkt_dol_srodek(self): return self.x + self.width/2, self.y + self.height

    def draw(self, painter): #ciecz
        poziom = self.zbiornik.aktualny_poziom_napelnienia()
        if poziom > 0:
            h_cieczy = self.height * poziom
            y_start = self.y + self.height - h_cieczy
            painter.setPen(Qt.NoPen)
            painter.setBrush(self.kolor_cieczy)
            painter.drawRect(int(self.x + 3), int(y_start), int(self.width - 6), int(h_cieczy - 2))

        pen = QPen(Qt.white, 4)
        pen.setJoinStyle(Qt.MiterJoin)
        painter.setPen(pen)
        painter.setBrush(Qt.NoBrush)
        painter.drawRect(int(self.x), int(self.y), int(self.width), int(self.height))

    # podpis
        painter.setPen(Qt.white)
        painter.drawText(int(self.x), int(self.y - 10), self.zbiornik.nazwa)