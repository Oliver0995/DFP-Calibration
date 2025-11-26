import numpy as np
import cv2
import matplotlib.pyplot as plt


def Phase_calc(Im, phase):
    """
    Phase shifting algorithm to calculate the wrapped phase map 'Phase' using
    the set of images 'Im' with phase differences 'phase'.
    
    Args:
    Im (list of numpy.ndarray): List of images of the projected fringes.
    phase (numpy.ndarray): Array of phase differences used in projection.
    
    Returns:
    numpy.ndarray: Wrapped phase map in the range [0, 2*pi).
    """
    N = len(Im)
    first_image_shape = cv2.cvtColor(Im[0], cv2.COLOR_BGR2GRAY).shape if Im[0].ndim == 3 else Im[0].shape
    num_sum = np.zeros(first_image_shape, dtype=np.float64)
    den_sum = np.zeros(first_image_shape, dtype=np.float64)
    
    for n in range(N):
        im = cv2.cvtColor(Im[n], cv2.COLOR_BGR2GRAY).astype(np.float64) if Im[n].ndim == 3 else Im[n].astype(np.float64)
        sin_component = np.sin(phase[n])
        cos_component = np.cos(phase[n])

        # Apply broadcasting if necessary
        if sin_component.size == 1:
            sin_component = np.full(im.shape, sin_component)
            cos_component = np.full(im.shape, cos_component)
        
        num_sum += im * sin_component
        den_sum += im * cos_component

    # Calculate the wrapped phase map and adjust range from (-pi, pi) to [0, 2pi)
    Phase = np.arctan2(-num_sum, den_sum)
    #print("Raw Phase Range:", np.min(Phase), np.max(Phase))
    Phase = np.mod(Phase + 2 * np.pi, 2 * np.pi)
    #print("Adjusted Phase Range:", np.min(Phase), np.max(Phase))


    # Normalize phase to be within 0 to 2pi
    
    # Determine regions of interest based on intensity variation
    intensity_variation = np.max(np.stack([cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float64) if img.ndim == 3 else img.astype(np.float64) for img in Im]), axis=0) - \
                          np.min(np.stack([cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float64) if img.ndim == 3 else img.astype(np.float64) for img in Im]), axis=0)
    thresh = 10
    roi = intensity_variation > thresh

    # Ensure roi is correctly shaped (2D) and matches Phase dimensions
    assert roi.ndim == 2 and roi.shape == Phase.shape, "ROI mask dimensions mismatch with Phase map dimensions"

    # Apply ROI mask
    Phase[~roi] = np.nan




    return Phase
    
    




