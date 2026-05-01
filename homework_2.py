import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QLabel, QVBoxLayout


class App(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Приветствие (PyQt6)")

        self.input = QLineEdit(self)
        self.input.setPlaceholderText("Введите имя")

        self.greet_btn = QPushButton("Поздороваться", self)
        self.greet_btn.clicked.connect(self.say_hello)

        self.clear_btn = QPushButton("Очистить", self)
        self.clear_btn.clicked.connect(self.clear_all)

        self.label = QLabel("", self)

        layout = QVBoxLayout()
        layout.addWidget(self.input)
        layout.addWidget(self.greet_btn)
        layout.addWidget(self.clear_btn)
        layout.addWidget(self.label)

        self.setLayout(layout)

    def say_hello(self):
        name = self.input.text().strip()

        if not name:
            self.label.setText("Введите имя!")
        else:
            self.label.setText(f"Привет, {name}!")

    def clear_all(self):
        self.input.clear()
        self.label.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = App()
    window.show()
    sys.exit(app.exec())