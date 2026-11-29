import sys
from tkinter import dialog

from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow

from dialogs.settings import Settings
from dialogs.about import About

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("../ui/MainWindow.ui", self)

        self.settings.triggered.connect(self.change_settings)
        self.about.triggered.connect(self.about_knowhub)

    def change_settings(self):
        dialog = Settings()
        dialog.exec()

    def about_knowhub(self):
        dialog = About()
        self.statusbar.showMessage("Здесь будут сообщения об ошибках")
        dialog.exec()
        self.statusbar.showMessage('')




def except_hook(cls, exception, traceback):
    sys.__excepthook__(cls, exception, traceback)


if __name__ == "__main__":
    sys.excepthook = except_hook
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
