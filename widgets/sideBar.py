from PyQt6 import uic
from PyQt6.QtWidgets import QWidget


class SideBar(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        uic.loadUi("../ui/sideBar.ui", self)

        self.listWidget.addItem(
            'Здесь будут группы данных, добавленных пользователем, при выборе группы, ее элементы откроются на mainContent')
