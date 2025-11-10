from PyQt6.QtWidgets import *
from CreateApp import CreateApp
class main:
    
    def main():
        app = QApplication([])

        # Create a Qt widget, which will be our window.
        window = CreateApp()
        window.show()  # IMPORTANT!!!!! Windows are hidden by default.

        # Start the event loop.
        app.exec()
    

      
      
        
    if __name__ == "__main__":
        main()
    