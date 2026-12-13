# a quick-note sticky app for writing things down
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QFileDialog, QVBoxLayout, QTextEdit, QMessageBox

# Main Window
class StickyNoteApp(QWidget):
    def __init__(self):
        super().__init__()

        # Stylesheet
        self.setStyleSheet("""
            QWidget {
                background-color: #fff9c4;
                font-family: 'Segoe UI', Arial;
            }
            QTextEdit {
                background-color: #fffde7;
                border: 1px solid #fbc02d;
                border-radius: 5px;
                font-size: 16px;
                padding: 10px;
            }
            QPushButton { 
                background-color: #fbc02d;
                border: 1px solid #f9a825;
                border-radius: 5px;
                padding: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #fdd835;
            }
        """)

        # Title of window
        self.setWindowTitle("Quik-Note")

        # Window size
        self.setMinimumSize(400, 400)

        # Text edit input
        self.textEdit = QTextEdit()

        # Buttons
        self.clear_button = QPushButton("Clear")
        self.save_button = QPushButton("Save")

        # Connecting button
        self.save_button.clicked.connect(self.save_text)    # type: ignore
        self.clear_button.clicked.connect(self.clear_text) # type: ignore

        # Adding elements to the window
        layout = QVBoxLayout()
        layout.addWidget(self.textEdit)
        layout.addWidget(self.clear_button)
        layout.addWidget(self.save_button)
        self.setLayout(layout)

        # Method to save text into a .txt file
    def save_text(self):
        content = self.textEdit.toPlainText().strip()

        if not content:
            QMessageBox.warning(self, "Empty Field", "Field cannot be empty")
            return

        file_dialog = QFileDialog()
        file_dialog.setNameFilter("Text Files (*.txt);;All files (*)")
        file_dialog.setDefaultSuffix("txt")
        file_dialog.setWindowTitle("Save File")
        file_dialog.setAcceptMode(QFileDialog.AcceptMode.AcceptSave)
        file_dialog.setViewMode(QFileDialog.ViewMode.Detail)

        if file_dialog.exec_():
            selected_file = file_dialog.selectedFiles()[0]

            with open(selected_file, 'w', encoding='utf-8') as f:
                f.write(content)
            print("Selected File for Saving:", selected_file)

    # Method to clear text in the field
    def clear_text(self):
        content = self.textEdit.toPlainText().strip()

        if content:
            msg = QMessageBox()
            msg.setIcon(QMessageBox.Icon.Warning)
            msg.setText("Are you sure you want to clear this text?")
            msg.setWindowTitle("Clear Text")
            msg.setStandardButtons(QMessageBox.StandardButton.Ok | QMessageBox.StandardButton.Cancel) #type: ignore
            if msg.exec_() == QMessageBox.StandardButton.Ok:
                self.textEdit.clear()
                return
            else:
                msg.close()
                return
        if not content:
            QMessageBox.warning(self, "Empty Field", "Field cannot be empty")
            return


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = StickyNoteApp()
    window.show()
    sys.exit(app.exec_())