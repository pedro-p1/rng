from PySide6.QtWidgets import QApplication, QLabel, QPushButton
from PySide6.QtCore import Qt
import sys

app = QApplication(sys.argv)

window = QLabel()
window.resize(1200, 800)
window.show()

button = QPushButton("click", window)
button.move(500,380)
button.resize(200,40)
button.show()

sys.exit(app.exec())