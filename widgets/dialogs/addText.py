from PyQt6 import uic
from PyQt6.QtWidgets import QDialog


class AddText(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        uic.loadUi("../ui/AddText.ui", self)