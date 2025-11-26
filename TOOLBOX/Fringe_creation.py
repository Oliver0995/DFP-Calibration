import numpy as np
from TOOLBOX.Fringe_gen import fringe_gen

def fringe_creation(device, period, Phase_num, dim, Res):
    """
    Generate multiple sinusoidal fringe patterns for various phase shifts at a single period.
    
    Parameters:
    - device: int, device number for screen/projector (1 for main, 2 for secondary, etc.)
    - period: float, period of the fringe.
    - phase_num: int, total number of phase steps to generate.
    - dim: int, orientation of the fringes (0 for vertical, 1 for horizontal).
    - res: tuple of (height, width), resolution of the pattern.
    
    Returns:
    - fringes: list of numpy.ndarrays, fringe patterns for each phase step.
    - data: dict, contains fringe data information including period, baseline, phases, resolution, and dimension.
    """
    # Baseline level of the fringe intensity (0 to 1)
    baseline = 0
    
    # Calculate required phases
    phase = np.arange(Phase_num) * (2 * np.pi / Phase_num)
    
    # Store fringe information
    Fringe_data = {
        'T': period,  # Period of the fringes
        'Baseline': baseline,
        'phase': phase,  # Using singular as it's a single array of phase values
        'ScreenResolution': Res,
        'Dimension': dim
    }
    

    # Generate fringes for each phase at the given period
    Fringes = [fringe_gen(Res, period, p, dim, baseline) for p in phase]

    return Fringes, Fringe_data
