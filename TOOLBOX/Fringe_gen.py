import numpy as np
import matplotlib.pyplot as plt

def fringe_gen(Res, period, phase, dim, baseline):
    """
    Generate a sinusoidal fringe pattern closely following the provided MATLAB logic.
    
    Parameters:
    - res: tuple of (height, width) specifying the resolution of the pattern.
    - T: float, period of the fringes.
    - phase: float, phase shift of the pattern in radians.
    - dim: int, orientation of the fringes (0 for vertical, 1 for horizontal).
    - baseline: float, baseline intensity level added to the pattern.
    
    Returns:
    - numpy.ndarray: 3-channel (RGB) sinusoidal fringe pattern as a numpy array.
    """


    # Assuming Res is defined similarly, e.g., Res = [height, width]
    height = Res[0]
    width = Res[1]

    # x and y values
    y, x = np.mgrid[-height//2:height//2, -width//2:width//2]

    if dim == 0:  # Vertical fringes
        fringe = np.sin((2 * np.pi / period) * x + phase) + 1
    elif dim == 1:  # Horizontal fringes
        fringe = np.sin((2 * np.pi / period) * y + phase) + 1
    
    # Normalize and adjust with baseline
    fringe = (fringe / 2) + baseline
    fringe = fringe / np.max(fringe)  # Normalize by the maximum value
    
    # Scale to 8-bit and convert to RGB
    fringe = np.uint8(255 * fringe)
    fringe = np.repeat(fringe[:, :, np.newaxis], 3, axis=2)
    
    return fringe

