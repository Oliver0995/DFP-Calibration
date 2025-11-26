from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QScreen

def screen_size(device_number):
    """
    Get the screen resolution of the specified monitor.

    Parameters:
    - device_number: int, monitor number to fetch the resolution for (1-indexed).

    Returns:
    - width: int, width of the screen in pixels.
    - height: int, height of the screen in pixels.
    """
    app = QApplication([])  # Temporary QApplication to access screen info
    screen = app.screens()[device_number]  # Get the specified screen, adjusting for 0-indexing
    size = screen.size()  # Get the size of the screen
    return size.width(), size.height()


