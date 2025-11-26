from TOOLBOX.load_images import multi_frequency_load
from TOOLBOX.Phase_calc import Phase_calc
import numpy as np
from scipy.ndimage import uniform_filter
from scipy.ndimage import convolve
from scipy.ndimage import uniform_filter, convolve, median_filter
import matplotlib.pyplot as plt

from TOOLBOX.load_images import multi_frequency_load
from TOOLBOX.Phase_calc import Phase_calc
import numpy as np
from scipy.ndimage import uniform_filter
from scipy.ndimage import convolve
from mpl_toolkits.mplot3d import Axes3D

def multi_frequency_unwrap2(filename, device, period, phase_num, dim, unwrap, Res, phase_num_2):
    if dim == 1:
        high_period = 2 * period
        med_freq_period = 6 * high_period
        low_freq_period = Res[0]
        dim_label = 'Horizontal'
    else:
        high_period = period
        med_freq_period = 4 * high_period
        med_freq_period2 = 4 * med_freq_period
        low_freq_period = Res[1]
        dim_label = 'Vertical'

    Images_high, Fringes_high, Fringe_data_high = multi_frequency_load(filename, device, high_period, phase_num, dim, Res)
    Phase = Phase_calc(Images_high, Fringe_data_high['phase'])

    if unwrap == 'hierarchical':
        Images_medium_H, _, Fringe_data_medium_H = multi_frequency_load(filename, device, med_freq_period, phase_num_2, dim, Res)
        Phase_mediumH = Phase_calc(Images_medium_H, Fringe_data_medium_H['phase'])

        Images_medium_L, _, Fringe_data_medium_L = multi_frequency_load(filename, device, med_freq_period2, phase_num_2, dim, Res)
        Phase_mediumL = Phase_calc(Images_medium_L, Fringe_data_medium_L['phase'])

        Images_low, _, Fringe_data_low = multi_frequency_load(filename, device, low_freq_period, phase_num_2, dim, Res)
        Phase_low = Phase_calc(Images_low, Fringe_data_low['phase'])

        K_mediumL = (Phase_low * (Fringe_data_low['T'] / Fringe_data_medium_L['T']) - Phase_mediumL) / (2 * np.pi)
        K_mediumL_r = np.round(K_mediumL)

        Phase_mediumL_unwrapped = Phase_mediumL + (2 * np.pi * K_mediumL_r)

        K_mediumH = (Phase_mediumL_unwrapped * (Fringe_data_medium_L['T'] / Fringe_data_medium_H['T']) - Phase_mediumH) / (2 * np.pi)
        K_mediumH_r = np.round(K_mediumH)

        Phase_mediumH_unwrapped = Phase_mediumH + (2 * np.pi * K_mediumH_r)

        K = (Phase_mediumH_unwrapped * (Fringe_data_medium_H['T'] / Fringe_data_high['T']) - Phase) / (2 * np.pi)
        K_r = np.round(K)

        Phase_map = Phase + (2 * np.pi * K_r)
    else:
        raise ValueError("Unrecognized unwrap method or no implementation available.")

    return Phase_map
