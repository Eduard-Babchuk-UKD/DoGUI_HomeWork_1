import sys
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QLineEdit,
    QPushButton,
    QLabel
)


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Практична робота 1")
        self.resize(300, 150)

        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Введіть текст...")

        self.button = QPushButton("Відобразити")

        self.label = QLabel("Тут буде текст")

        layout = QVBoxLayout()

        layout.addWidget(self.input_field)
        layout.addWidget(self.button)
        layout.addWidget(self.label)

        self.setLayout(layout)

        self.button.clicked.connect(self.show_text)

    def show_text(self):
        text = self.input_field.text()
        self.label.setText(text)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())