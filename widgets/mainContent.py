from PyQt6 import uic
from PyQt6.QtWidgets import QWidget


class MainContent(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        uic.loadUi("../ui/mainContent.ui", self)

        self.listWidget.addItem(
            'Здесь будут элементы группы, выбраной пользователем в sideBar, при выборе элемента откроется окно с действиями')
