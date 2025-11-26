import numpy as np
import os
import cv2
from TOOLBOX.Fringe_creation import fringe_creation

def multi_frequency_load(filename, device, period, phase_num, dim, Res):
    """"
    Load images and generate fringe data for single-frequency fringe projection.
    
    Parameters:
    - filename: str, directory name where images are stored.
    - device: int, device number for screen/projector (1 for main, 2 for secondary, etc.).
    - period: float, period of the fringe.
    - phase_num: int, total number of phase steps to generate.
    - dim: int, orientation of the fringes (0 for vertical, 1 for horizontal).
    - Res: tuple of (height, width), resolution of the pattern.
    
    Returns:
    - Images: list of numpy.ndarrays, loaded images for each phase.
    - Fringes: list of numpy.ndarrays, fringe patterns for each phase step.
    - fringe_data: dict, contains fringe data information including period, baseline, phases, resolution, and dimension.
    """
    

    # Generate fringe data
    Fringes, Fringe_data = fringe_creation(device, period, phase_num, dim, Res)
    


    # Load images
    Images = []
    for m in range(1, phase_num + 1):
        image_path = os.path.join(filename, f"Img_P{Fringe_data['T']}_S{m}.bmp")
        if not os.path.exists(image_path):
            print(f"File not found: {image_path}")
        image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        if image is None:
            print(f"Warning: Could not load image at {image_path}")
            continue
        Images.append(image)

    if not Images:
        raise Exception("No images were loaded. Please check the file paths and names.")

    return Images, Fringes, Fringe_data

"""def multi_frequency_load(filename, device, period, phase_num, dim, Res):
    "
    Load images and generate fringe data for single-frequency fringe projection.
    
    Parameters:
    - filename: str, directory name where images are stored.
    - device: int, device number for screen/projector (1 for main, 2 for secondary, etc.).
    - period: float, period of the fringe.
    - phase_num: int, total number of phase steps to generate.
    - dim: int, orientation of the fringes (0 for vertical, 1 for horizontal).
    - Res: tuple of (height, width), resolution of the pattern.
    
    Returns:
    - Images: list of numpy.ndarrays, loaded images for each phase.
    - Fringes: list of numpy.ndarrays, fringe patterns for each phase step.
    - fringe_data: dict, contains fringe data information including period, baseline, phases, resolution, and dimension.
    "
    # Determine correct filename period based on conditions
    if dim == 1 :
        filename_period = 2 * period  # Double the period in filename under specified conditions
    else:
        filename_period = period

    # Generate fringe data
    Fringes, Fringe_data = fringe_creation(device, period, phase_num, dim, Res)
    
    # Determine correct filename period based on conditions
    if dim == 1 and period == period or period == 'med_freq_period' :
        filename_period = 2 * period  # Double the period in filename under specified conditions
    else:
        filename_period = period

    # Load images
    Images = []
    for m in range(1, phase_num + 1):
        image_path = os.path.join(filename, f"Img_P{int(filename_period)}_S{m}.bmp")
        if not os.path.exists(image_path):
            print(f"File not found: {image_path}")
        image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        if image is None:
            print(f"Warning: Could not load image at {image_path}")
            continue
        Images.append(image)

    if not Images:
        raise Exception("No images were loaded. Please check the file paths and names.")

    return Images, Fringes, Fringe_data"""







