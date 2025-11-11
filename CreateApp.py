from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from CreateTimeLineFile import CreateTimeLine
class CreateApp(QMainWindow):
    timeLine = CreateTimeLine()
    def __init__(self):
        super().__init__()
        widget = QWidget()
        self.setWindowTitle("My App")

        self.setFixedSize(QSize(800, 600))
        layout = QGridLayout()
        label = QLabel("What did you do today?", widget)
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(label, 0, 0)
        
        textBox = QPlainTextEdit(widget)
        layout.addWidget(textBox, 1, 0)
        
        enterButton = QPushButton("Enter", widget)
        enterButton.clicked.connect(lambda: self.EnterInput(textBox))
        layout.addWidget(enterButton, 2, 0)
        
        widget.setLayout(layout)
        self.setCentralWidget(widget)
        toolbar = QToolBar("My main toolbar")
        toolbar.setMovable(False)
        self.addToolBar(toolbar)
        self.setStatusBar(QStatusBar(self))
        
        
        file_button = self.CreateAction("file",self.toolbar_button_clicked)
        save_button = self.CreateAction("save", self.toolbar_button_clicked)
        quit_button = self.CreateAction("Quit", self.QuitApp)
        menu = self.menuBar()

        file_menu = menu.addMenu("&File")
        
        file_menu.addAction(file_button)
        menu.addAction(save_button)
        menu.addAction(quit_button)

    def toolbar_button_clicked(self, s):
        print("click", s)
        
    def CreateAction(self, text, func):
        button = QAction(text, self)
        button.triggered.connect(func)
        return button
    
    def EnterInput(self, textBox_):
        if textBox_.toPlainText() == "":
            print("No input entered")
        else:
            self.timeLine.AddText(textBox_.toPlainText())
            textBox_.setPlainText("")
    
    def QuitApp(self):
        QApplication.quit()