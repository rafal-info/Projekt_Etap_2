from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPen
from gui.element_graficzny_klasa_bazowa import ElementGraficzny
class WidokZaworu(ElementGraficzny):
    def __init__(self ,zawor, x,y, rozmiar=24):
        self.zawor=zawor
        super().__init__(x,y)
        self.rozmiar=rozmiar
    def draw(self, painter):
        tryb_zaworu=self.zawor.otwarty
        painter.setBrush(Qt.red)
        if tryb_zaworu == True:
            painter.setBrush(Qt.green)
        pen = QPen(Qt.white, 3)
        painter.setPen(pen)
        painter.drawRect(int(self.x - self.rozmiar/2), int(self.y - self.rozmiar/2), int(self.rozmiar),int(self.rozmiar))

        painter.setPen(Qt.white)
        painter.drawText(int(self.x + self.rozmiar + 5), int(self.y - self.rozmiar/2), self.zawor.nazwa)