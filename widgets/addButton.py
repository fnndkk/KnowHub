from PyQt6.QtWidgets import QPushButton, QMenu
from PyQt6.QtCore import QPoint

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
            print('text')
        elif action.text() == 'Изображение':
            print('pic')
        elif action.text() == 'Ссылка':
            print('url')
        else:
            print('file')


