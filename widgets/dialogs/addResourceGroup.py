from PyQt6.QtWidgets import QDialog, QDialogButtonBox
from PyQt6 import uic


class AddResourceDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        uic.loadUi("../ui/AddResourceDialog.ui", self)

        self.buttonBox.button(QDialogButtonBox.StandardButton.Ok).setEnabled(False)

        self.lineEdit.textChanged.connect(self.validation_check)

    def get_name(self):
        return self.lineEdit.text().strip()

    def validation_check(self):
        if not self.lineEdit.text().strip():
            (self.buttonBox.button(QDialogButtonBox.StandardButton.Ok)
             .setEnabled(False))
        else:
            (self.buttonBox.button(QDialogButtonBox.StandardButton.Ok)
             .setEnabled(True))





