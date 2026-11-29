from PyQt6.QtCore import QPoint
from PyQt6.QtWidgets import QPushButton, QMenu

from dialogs.addURL import AddURL
from dialogs.addFile import AddFile
from dialogs.addImg import AddImg
from dialogs.addText import AddText


class AddButton(QPushButton):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setText('Добавить ресурс')
        self.clicked.connect(self.show_menu)

    def show_menu(self):
        menu = QMenu()
        menu.addAction("Текст")
        menu.addAction("Изображение")
        menu.addAction("Ссылка")
        menu.addAction('Файл')

        menu.triggered.connect(self.choice)

        menu.exec(self.mapToGlobal(QPoint(0, 0)))

    def choice(self, action):
        if action.text() == 'Текст':
            dialog = AddText(self)
            dialog.exec()
        elif action.text() == 'Изображение':
            dialog = AddImg(self)
            dialog.exec()
        elif action.text() == 'Ссылка':
            dialog = AddURL(self)
            dialog.exec()
        else:
            dialog = AddFile(self)
            dialog.exec()
