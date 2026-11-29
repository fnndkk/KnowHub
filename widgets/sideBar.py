from PyQt6 import uic
from PyQt6.QtWidgets import QWidget

from dialogs.addResourceGroup import AddResourceDialog


class SideBar(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        uic.loadUi("../ui/sideBar.ui", self)

        self.addGroupButton.clicked.connect(self.add_group)

        self.listWidget.addItem(
            'Здесь будут группы данных, добавленных пользователем, при выборе группы, ее элементы откроются на mainContent')

    def add_group(self):
        dialog = AddResourceDialog(self)
        dialog.exec()
        if dialog.result() == 1:
            self.listWidget.addItem(dialog.get_name())
