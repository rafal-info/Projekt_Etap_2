from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QPen
from gui.element_graficzny_klasa_bazowa import ElementGraficzny
class WidokPompy(ElementGraficzny):
    def __init__(self, pompa, x, y, promien=20):
        super().__init__(x,y)
        self.promien=promien
        self.pompa=pompa
    def draw(self, painter):
        tryb_pompy = self.pompa.wlaczona
        painter.setBrush(QColor(255,0,0,200))
        #uprosiclem if, usunalem true
        if tryb_pompy:
            painter.setBrush(QColor(0,255,0,200))
        pen = QPen(Qt.white, 4)
        painter.setPen(pen)
        painter.drawEllipse(int(self.x-self.promien ), int(self.y-self.promien), int(self.promien*2), int(self.promien*2))

        painter.setPen(Qt.white)
        painter.drawText(int(self.x+self.promien+5), int(self.y- self.promien), self.pompa.nazwa)