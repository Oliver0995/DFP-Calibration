import sys
from PyQt5 import QtWidgets, QtGui, QtCore
import numpy as np


def display_fullscreen(image, device_number):
    """
    Display an image in full screen on the specified screen.
    """
    app = QtWidgets.QApplication(sys.argv)  # This might raise an issue if called multiple times in an interactive session
    widget = QtWidgets.QLabel()
    pixmap = QtGui.QPixmap(QtGui.QImage(image.data, image.shape[1], image.shape[0], QtGui.QImage.Format_RGB888))
    widget.setPixmap(pixmap)
    widget.setWindowFlags(QtCore.Qt.WindowStaysOnTopHint | QtCore.Qt.FramelessWindowHint)
    widget.showFullScreen()

    screen = app.screens()[device_number]  # Select the target screen
    widget.move(screen.geometry().x(), screen.geometry().y())
    widget.resize(screen.geometry().width(), screen.geometry().height())

    sys.exit(app.exec_())