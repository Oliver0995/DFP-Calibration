from pypylon import pylon
import time

def connect_machine_vision(exposure_time):
    """
    Connects to a Basler camera using the Pypylon library and configures it.
    Args:
    - exposure_time (int): Desired exposure time in microseconds.

    Returns:
    - camera (pylon.InstantCamera): Configured camera object ready for capturing images.
    """

    # Connecting to the first available camera
    camera = pylon.InstantCamera(pylon.TlFactory.GetInstance().CreateFirstDevice())
    camera.Open()

    # Print the model name of the camera
    print("Using Camera: ", camera.GetDeviceInfo().GetModelName())

    # Set the pixel format to Mono8
    camera.PixelFormat.SetValue("Mono8")

    # Set parameters for grabbing
    camera.StartGrabbingMax(10000)  # Allow max 10,000 grab operations on the camera

    # Set camera exposure settings
    camera.ExposureAuto.SetValue("Off")  # Turn off auto exposure
    camera.ExposureTime.SetValue(exposure_time)  # Set exposure time in microseconds

    print(f"Camera connected and configured with exposure time: {exposure_time} µs")

    return camera

