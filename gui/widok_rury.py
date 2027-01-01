
from PyQt5 . QtCore import Qt, QPointF
from PyQt5 . QtGui import  QColor , QPen , QPainterPath
class WidokRury:
    def __init__(self, rura, punkty , grubosc =12 , kolor = Qt . gray, kolor_cieczy = QColor(0, 180, 255)):
        self.rura=rura
        self.punkty = [QPointF(float(p[0]), float(p[1])) for p in punkty]
        self.grubosc = grubosc
        self.kolor_rur = kolor
        self.kolor_cieczy=kolor_cieczy
    def draw(self, painter):
        if len(self.punkty) < 2:
            return

        path = QPainterPath()
        path.moveTo(self.punkty[0])
        for p in self.punkty[1:]:
            path.lineTo(p)

        #obudowa rury
        pen_rura = QPen(self.kolor_rur, self.grubosc, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)
        painter.setPen(pen_rura)
        painter.setBrush(Qt.NoBrush)
        painter.drawPath(path)

        #cieczy w rurze
        if self.rura.czy_plynie:
            pen_ciecz = QPen(self.kolor_cieczy, self.grubosc - 4, Qt.SolidLine,Qt.RoundCap, Qt.RoundJoin)
            painter.setPen(pen_ciecz)
            painter.drawPath(path)


