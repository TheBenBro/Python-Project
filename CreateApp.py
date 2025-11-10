from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
class CreateApp(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("My App")
        button = QPushButton("Press Me!")
        self.setFixedSize(QSize(800, 600))
        self.setCentralWidget(button)