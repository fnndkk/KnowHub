from PyQt6.QtWidgets import QApplication, QMainWindow, QSizePolicy
from PyQt6.QtCore import Qt
from PyQt6 import uic
import sys

from widgets.addButton import AddButton
from widgets.sideBar import SideBar
from widgets.mainContent import MainContent


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("../ui/MainWindow.ui", self)





def except_hook(cls, exception, traceback):
    sys.__excepthook__(cls, exception, traceback)


if __name__ == "__main__":
    sys.excepthook = except_hook
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())