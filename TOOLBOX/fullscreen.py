from PyQt5 import QtWidgets, QtGui, QtCore
import sys
from PIL import Image

def fullscreen(image_path, device_number=1):
    """
    Display an image in full screen on a specified monitor.

    Parameters:
    - image_path: str, path to the image file.
    - device_number: int, monitor number to display the image on (1-indexed).
    """
    app = QtWidgets.QApplication(sys.argv)
    screen = app.screens()[device_number - 1]
    
    widget = QtWidgets.QLabel()
    pixmap = QtGui.QPixmap(image_path)

    # Check if image resolution matches the screen resolution
    screen_size = screen.size()
    if pixmap.height() != screen_size.height() or pixmap.width() != screen_size.width():
        raise ValueError(f"Image resolution must match the screen resolution ({screen_size.width()}x{screen_size.height()}).")

    widget.setPixmap(pixmap)
    widget.setWindowFlags(QtCore.Qt.WindowStaysOnTopHint | QtCore.Qt.FramelessWindowHint)
    widget.showFullScreen()

    sys.exit(app.exec_())

# Example usage:
image_path = 'path_to_your_image.jpg'  # path to the image
fullscreen(image_path, device_number=1)  # Display on the primary monitor
